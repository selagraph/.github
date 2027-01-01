# SPDX-License-Identifier: MIT
"""Audit the license and governance files of every Selagraph repository.

The repository matrix (expected licenses, license files, package manifests,
dependency automation, required branch-protection checks) is in
``scripts/org_matrix.json``.

Modes:
  --self          check the selagraph/.github repository itself (CI gate)
  --local [ROOT]  check the local clones under ROOT (default ~/src/selagraph)
  --github        check the repositories through the GitHub API (needs gh)

Examples:
  python3 scripts/check_org_licenses.py --self
  python3 scripts/check_org_licenses.py --local
  python3 scripts/check_org_licenses.py --github --strict --advisory

With --strict the follow-ups (own CONTRIBUTING/SECURITY, dependency automation,
branch protection, security settings) are reported as problems too. With
--advisory the exit status is always 0; the report is still printed.
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parent
sys.path.insert(0, str(HERE))

import check_repo_license as crl  # noqa: E402


def load_matrix() -> dict:
    return json.loads((HERE / "org_matrix.json").read_text(encoding="utf-8"))


def gh_api(endpoint: str) -> tuple[int, str, str]:
    result = subprocess.run(
        ["gh", "api", endpoint],
        capture_output=True,
        text=True,
        env=os.environ.copy(),
    )
    return result.returncode, result.stdout, result.stderr


def gh_json(endpoint: str, allow_missing: bool = False):
    code, out, err = gh_api(endpoint)
    if code != 0:
        if allow_missing and ("404" in err or "Not Found" in err or "Branch not protected" in err):
            return None
        raise RuntimeError(f"gh api {endpoint}: {err.strip()[:300]}")
    if not out.strip():
        return {}
    return json.loads(out)


def local_repo_path(root: Path, name: str) -> Path | None:
    if name == ".github":
        for candidate in (root / ".github", REPO_ROOT):
            if candidate.is_dir() and (candidate / "scripts").is_dir():
                return candidate
        return None
    path = root / name
    return path if path.is_dir() else None


def check_local(matrix: dict, root: Path, p: crl.Problems, followups: list[str]) -> None:
    for repo in matrix["repos"]:
        name = repo["name"]
        path = local_repo_path(root, name)
        if path is None:
            print(f"{name}: not cloned under {root} — skipped")
            continue
        before = len(p.items)
        crl.check_license_files(path, repo["license"], p)
        for manifest in repo["manifests"]:
            crl.check_manifest(path, manifest, p)
        automation = [a for a in repo["automation"] if (path / a).exists()]
        if repo["automation"] and not automation:
            followups.append(f"{name}: missing dependency automation ({' or '.join(repo['automation'])})")
        pointers = []
        for kind, filename in [("CONTRIBUTING", "CONTRIBUTING.md"), ("SECURITY", "SECURITY.md")]:
            pointers.append(f"{kind} own" if (path / filename).exists() else f"{kind} org-default")
        status = "ok" if len(p.items) == before else f"{len(p.items) - before} problem(s)"
        print(
            f"{name}: license {repo['license']} {status}; "
            f"automation {', '.join(automation) if automation else 'none'}; "
            f"{', '.join(pointers)}"
        )


def decode_contents(data) -> str | None:
    if not isinstance(data, dict) or "content" not in data:
        return None
    return base64.b64decode(data["content"]).decode("utf-8", errors="replace")


def check_github(matrix: dict, p: crl.Problems, followups: list[str]) -> None:
    org = matrix["org"]
    for repo in matrix["repos"]:
        name = repo["name"]
        full = f"{org}/{name}"
        before = len(p.items)
        try:
            meta = gh_json(f"repos/{full}")
        except Exception as exc:  # auth or network: report as a problem
            p.check(False, f"{name}: cannot read repository metadata: {exc}")
            print(f"{name}: unavailable ({exc})")
            continue

        # 1. GitHub license detection.
        spdx = (meta.get("license") or {}).get("spdx_id")
        p.check(
            spdx == repo["github_license"],
            f"{name}: GitHub license is {spdx!r}, expected {repo['github_license']!r}",
        )

        # 2. License files and their content.
        for filename, needles in crl.LICENSE_FILES[repo["license"]].items():
            try:
                body = decode_contents(gh_json(f"repos/{full}/contents/{filename}", allow_missing=True))
            except Exception as exc:
                body = None
                p.check(False, f"{name}/{filename}: cannot read: {exc}")
            if body is None:
                p.check(False, f"{name}: missing {filename}")
                continue
            for needle in needles:
                p.check(needle in body, f"{name}/{filename}: expected {needle!r}")
            if filename == "NOTICE":
                p.check(
                    "CC-BY-4.0" in body or "MIT" in body,
                    f"{name}/NOTICE: no SPDX license identifier",
                )

        # 3. Manifest license declarations.
        for manifest in repo["manifests"]:
            try:
                body = decode_contents(gh_json(f"repos/{full}/contents/{manifest}", allow_missing=True))
            except Exception as exc:
                body = None
                p.check(False, f"{name}/{manifest}: cannot read: {exc}")
            if body is None:
                p.check(False, f"{name}: manifest {manifest} missing")
                continue
            crl.check_manifest_text(manifest, body, p)

        # 4. Own pointers and dependency automation (follow-ups until added).
        pointers = []
        for kind, filename in [("CONTRIBUTING", "CONTRIBUTING.md"), ("SECURITY", "SECURITY.md")]:
            exists = gh_json(f"repos/{full}/contents/{filename}", allow_missing=True) is not None
            pointers.append(f"{kind} own" if exists else f"{kind} org-default")
            if not exists:
                followups.append(f"{name}: own {filename} pointer missing (org default applies)")
        automation = [a for a in repo["automation"] if gh_json(f"repos/{full}/contents/{a}", allow_missing=True) is not None]
        if repo["automation"] and not automation:
            followups.append(f"{name}: missing dependency automation ({' or '.join(repo['automation'])})")

        # 5. Branch protection on main.
        prot = gh_json(f"repos/{full}/branches/main/protection", allow_missing=True)
        if prot is None:
            branch = "none"
            missing_checks = list(repo["required_checks"])
            review = 0
        else:
            checks = (prot.get("required_status_checks") or {}).get("contexts") or []
            reviews = prot.get("required_pull_request_reviews") or {}
            review = reviews.get("required_approving_review_count", 0) if reviews else 0
            missing_checks = [c for c in repo["required_checks"] if c not in checks]
            branch = f"protected, checks {checks}, reviews {review}"
        if prot is None or missing_checks or review < 1:
            followups.append(
                f"{name}: branch protection — "
                + ("not protected" if prot is None else f"missing checks {missing_checks}, reviews {review}")
            )

        # 6. Security settings.
        try:
            pvr = bool(gh_json(f"repos/{full}/private-vulnerability-reporting").get("enabled"))
        except Exception:
            pvr = False
        code, _, _ = gh_api(f"repos/{full}/vulnerability-alerts")
        alerts = code == 0
        try:
            updates = bool(gh_json(f"repos/{full}/automated-security-fixes").get("enabled"))
        except Exception:
            updates = False
        sa = meta.get("security_and_analysis") or {}
        scanning = (sa.get("secret_scanning") or {}).get("status") == "enabled"
        push_prot = (sa.get("secret_scanning_push_protection") or {}).get("status") == "enabled"
        disabled = [
            label
            for label, enabled in [
                ("private-vulnerability-reporting", pvr),
                ("dependabot-alerts", alerts),
                ("dependabot-security-updates", updates),
                ("secret-scanning", scanning),
                ("secret-scanning-push-protection", push_prot),
            ]
            if not enabled
        ]
        if disabled:
            followups.append(f"{name}: security settings disabled: {', '.join(disabled)}")

        status = "ok" if len(p.items) == before else f"{len(p.items) - before} problem(s)"
        print(
            f"{name}: license {repo['license']} ({spdx}) {status}; "
            f"automation {', '.join(automation) if automation else 'none'}; "
            f"{', '.join(pointers)}; branch {branch}; "
            f"security {'on' if not disabled else 'off: ' + ', '.join(disabled)}"
        )


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--self", action="store_true", help="check selagraph/.github itself")
    parser.add_argument("--local", nargs="?", const="", metavar="ROOT", help="check local clones under ROOT")
    parser.add_argument("--github", action="store_true", help="check repositories through the GitHub API")
    parser.add_argument("--strict", action="store_true", help="report follow-ups as problems")
    parser.add_argument("--advisory", action="store_true", help="always exit 0 (report only)")
    args = parser.parse_args(argv)

    matrix = load_matrix()
    p = crl.Problems()
    followups: list[str] = []

    if args.self:
        crl.check_self(REPO_ROOT, p)
    if args.local is not None:
        root = Path(args.local).expanduser() if args.local else Path("~/src/selagraph").expanduser()
        check_local(matrix, root, p, followups)
    if args.github:
        check_github(matrix, p, followups)
    if not (args.self or args.local is not None or args.github):
        parser.error("give at least one of --self, --local, --github")

    if args.strict:
        p.items.extend(followups)
        followups = []

    if followups:
        print(f"\nfollow-ups ({len(followups)}):")
        for item in followups:
            print("  - " + item)
    if p.items:
        print(f"\nproblem(s) ({len(p.items)}):", file=sys.stderr)
        for item in p.items:
            print("  - " + item, file=sys.stderr)
        if args.advisory:
            print("advisory mode: problems reported, exit status 0")
            return 0
        return 1
    print("\nok: licenses and governance files are consistent")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
