# SPDX-License-Identifier: MIT
"""Audit and apply the org-wide repository settings for selagraph.

Checks and, with --apply, sets for every repository in scripts/org_matrix.json:

  security          private vulnerability reporting, Dependabot alerts,
                    Dependabot security updates, secret scanning and secret
                    scanning push protection — additive: only enabled, never
                    disabled.
  branch-protection required status checks (the repository's CI checks and
                    cla/ribose), one approving review, no force pushes and no
                    deletions on main.

Without --apply (or with --check) the script only reports; --apply is required
to change anything. The script never disables a setting: a setting that is
already enabled is left unchanged, and existing required status checks are
kept (the desired checks are added).

Usage:
  python3 scripts/org_settings.py                 # dry-run report
  python3 scripts/org_settings.py --check         # exit 1 when something is missing
  python3 scripts/org_settings.py --apply         # enable security settings and branch protection
  python3 scripts/org_settings.py --apply --only security --repo selagraph-rs
  python3 scripts/org_settings.py --apply --only branch-protection

Requires the gh CLI authenticated as an organization owner (or a token with
admin permission on the repositories).
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_matrix() -> dict:
    return json.loads((HERE / "org_matrix.json").read_text(encoding="utf-8"))


def gh(method: str, endpoint: str, body: dict | None = None) -> tuple[int, str, str]:
    """Run one gh api call; return (returncode, stdout, stderr)."""
    cmd = ["gh", "api", "--method", method, endpoint]
    stdin = None
    if body is not None:
        cmd += ["--input", "-"]
        stdin = json.dumps(body)
    result = subprocess.run(
        cmd,
        input=stdin,
        capture_output=True,
        text=True,
        env=os.environ.copy(),
    )
    return result.returncode, result.stdout, result.stderr


def gh_json(method: str, endpoint: str, allow_missing: bool = False):
    code, out, err = gh(method, endpoint)
    if code != 0:
        if allow_missing and ("404" in err or "Not Found" in err or "Branch not protected" in err):
            return None
        raise RuntimeError(f"gh api {method} {endpoint}: {err.strip()[:300]}")
    if not out.strip():
        return {}
    return json.loads(out)


def get_security(org: str, name: str) -> dict:
    full = f"{org}/{name}"
    meta = gh_json("GET", f"repos/{full}")
    sa = meta.get("security_and_analysis") or {}
    try:
        pvr = bool(gh_json("GET", f"repos/{full}/private-vulnerability-reporting").get("enabled"))
    except RuntimeError:
        pvr = False
    code, _, _ = gh("GET", f"repos/{full}/vulnerability-alerts")
    alerts = code == 0
    try:
        updates = bool(gh_json("GET", f"repos/{full}/automated-security-fixes").get("enabled"))
    except RuntimeError:
        updates = False
    return {
        "private-vulnerability-reporting": pvr,
        "dependabot-alerts": alerts,
        "dependabot-security-updates": updates,
        "secret-scanning": (sa.get("secret_scanning") or {}).get("status") == "enabled",
        "secret-scanning-push-protection": (sa.get("secret_scanning_push_protection") or {}).get("status")
        == "enabled",
    }


def apply_security(org: str, name: str) -> list[str]:
    full = f"{org}/{name}"
    actions = []
    for label, method, endpoint in [
        ("private-vulnerability-reporting", "PUT", f"repos/{full}/private-vulnerability-reporting"),
        ("dependabot-alerts", "PUT", f"repos/{full}/vulnerability-alerts"),
        ("dependabot-security-updates", "PUT", f"repos/{full}/automated-security-fixes"),
    ]:
        code, _, err = gh(method, endpoint)
        if code != 0:
            actions.append(f"FAILED {label}: {err.strip()[:200]}")
        else:
            actions.append(f"enabled {label}")
    code, _, err = gh(
        "PATCH",
        f"repos/{full}",
        {
            "security_and_analysis": {
                "secret_scanning": {"status": "enabled"},
                "secret_scanning_push_protection": {"status": "enabled"},
            }
        },
    )
    if code != 0:
        actions.append(f"FAILED secret-scanning: {err.strip()[:200]}")
    else:
        actions.append("enabled secret-scanning")
        actions.append("enabled secret-scanning-push-protection")
    return actions


def get_protection(org: str, name: str):
    prot = gh_json("GET", f"repos/{org}/{name}/branches/main/protection", allow_missing=True)
    if prot is None:
        return None
    checks = (prot.get("required_status_checks") or {}).get("contexts") or []
    reviews = prot.get("required_pull_request_reviews") or {}
    return {
        "contexts": checks,
        "reviews": reviews.get("required_approving_review_count", 0) if reviews else 0,
        "enforce_admins": bool((prot.get("enforce_admins") or {}).get("enabled")),
        "strict": bool((prot.get("required_status_checks") or {}).get("strict")),
        "allow_force_pushes": bool((prot.get("allow_force_pushes") or {}).get("enabled")),
        "allow_deletions": bool((prot.get("allow_deletions") or {}).get("enabled")),
    }


def protection_problems(repo: dict, current) -> list[str]:
    desired = repo["required_checks"]
    if current is None:
        return [f"not protected (want checks {desired}, 1 review)"]
    problems = []
    missing = [c for c in desired if c not in current["contexts"]]
    if missing:
        problems.append(f"missing required checks {missing}")
    if current["reviews"] < 1:
        problems.append("no required pull request review")
    if current["allow_force_pushes"]:
        problems.append("force pushes allowed")
    if current["allow_deletions"]:
        problems.append("branch deletions allowed")
    return problems


def apply_branch_protection(org: str, name: str, repo: dict, current) -> list[str]:
    contexts = list(repo["required_checks"])
    if current:
        for check in current["contexts"]:
            if check not in contexts:
                contexts.append(check)
    body = {
        "required_status_checks": {"strict": current["strict"] if current else False, "contexts": contexts},
        "enforce_admins": current["enforce_admins"] if current else True,
        "required_pull_request_reviews": {"required_approving_review_count": 1},
        "restrictions": None,
        "allow_force_pushes": False,
        "allow_deletions": False,
    }
    code, _, err = gh("PUT", f"repos/{org}/{name}/branches/main/protection", body)
    if code != 0:
        return [f"FAILED branch protection: {err.strip()[:200]}"]
    return [f"branch protection set: checks {contexts}, 1 review, no force pushes, no deletions"]


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="exit 1 when a setting is missing")
    parser.add_argument("--apply", action="store_true", help="apply the missing settings (default: dry-run)")
    parser.add_argument(
        "--only",
        default="security,branch-protection",
        help="comma-separated subset of: security, branch-protection",
    )
    parser.add_argument("--repo", action="append", default=[], help="limit to a repository (repeatable)")
    parser.add_argument("--advisory", action="store_true", help="always exit 0 (report only)")
    args = parser.parse_args(argv)

    matrix = load_matrix()
    org = matrix["org"]
    only = {part.strip() for part in args.only.split(",") if part.strip()}
    unknown = only - {"security", "branch-protection"}
    if unknown:
        parser.error(f"unknown --only value(s): {', '.join(sorted(unknown))}")

    repos = matrix["repos"]
    if args.repo:
        wanted = set(args.repo)
        repos = [r for r in repos if r["name"] in wanted]
        missing = wanted - {r["name"] for r in repos}
        if missing:
            parser.error(f"unknown repository: {', '.join(sorted(missing))}")

    drift = 0
    failures = 0
    for repo in repos:
        name = repo["name"]
        print(f"== {name}")
        if "security" in only:
            try:
                current = get_security(org, name)
            except RuntimeError as exc:
                print(f"  security: cannot read ({exc})")
                failures += 1
                current = {}
            disabled = [k for k, v in current.items() if not v]
            if disabled:
                drift += 1
                print(f"  security: disabled {', '.join(disabled)}")
                if args.apply:
                    for action in apply_security(org, name):
                        print(f"    {action}")
                        if action.startswith("FAILED"):
                            failures += 1
            else:
                print("  security: all enabled")
        if "branch-protection" in only:
            try:
                current = get_protection(org, name)
                problems = protection_problems(repo, current)
            except RuntimeError as exc:
                print(f"  branch-protection: cannot read ({exc})")
                failures += 1
                problems = []
                current = None
            if problems:
                drift += 1
                print(f"  branch-protection: {', '.join(problems)}")
                if args.apply:
                    for action in apply_branch_protection(org, name, repo, current):
                        print(f"    {action}")
                        if action.startswith("FAILED"):
                            failures += 1
            else:
                print(f"  branch-protection: ok ({current['contexts']})")

    print(f"\n{drift} drift item(s), {failures} failure(s)")
    if failures:
        return 0 if args.advisory else 1
    if args.check and drift and not args.apply:
        return 0 if args.advisory else 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
