# SPDX-License-Identifier: MIT
"""Validate the governance templates, workflows and the org matrix.

Checks:
  * scripts/org_matrix.json is internally consistent with the license matrix;
  * every ecosystem has a Renovate and a Dependabot template, and every
    template parses (JSON / YAML) and has the required shape;
  * the combined Dependabot template covers every ecosystem;
  * .github/dependabot.yml covers the .github repository's ecosystems;
  * every workflow under .github/workflows/ and templates/ci/license.yml
    parses and begins with the MIT SPDX header;
  * the license templates for the repositories that still lack a LICENSE
    exist and carry the CC BY 4.0 identifier.

Needs PyYAML (`pip install PyYAML`).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parent
sys.path.insert(0, str(HERE))

import check_repo_license as crl  # noqa: E402

try:
    import yaml
except ImportError:  # pragma: no cover
    print("validate_templates: PyYAML is required (pip install PyYAML)", file=sys.stderr)
    sys.exit(1)

ECOSYSTEMS = {"cargo", "pip", "bundler", "npm", "github-actions"}
AUTOMATION = {"renovate.json", ".github/dependabot.yml"}
RENOVATE_TEMPLATE = {
    "cargo": "cargo.json",
    "pip": "python.json",
    "bundler": "bundler.json",
    "npm": "npm.json",
    "github-actions": "github-actions.json",
}
DEPENDABOT_TEMPLATE = {
    "cargo": "cargo.yml",
    "pip": "pip.yml",
    "bundler": "bundler.yml",
    "npm": "npm.yml",
    "github-actions": "github-actions.yml",
}
LICENSE_TEMPLATE_REPOS = ["selagraph", "selagraph.github.io", "testsuite"]


class Problems:
    def __init__(self) -> None:
        self.items: list[str] = []

    def check(self, condition: bool, message: str) -> None:
        if not condition:
            self.items.append(message)


def load_yaml(path: Path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def check_matrix(p: Problems) -> dict:
    matrix = json.loads((HERE / "org_matrix.json").read_text(encoding="utf-8"))
    p.check(isinstance(matrix.get("repos"), list) and len(matrix["repos"]) > 0, "org_matrix.json: no repos")
    names = [repo.get("name") for repo in matrix["repos"]]
    p.check(len(names) == len(set(names)), f"org_matrix.json: duplicate repository names {names}")
    for repo in matrix["repos"]:
        name = repo.get("name", "?")
        for key in ["name", "license", "github_license", "license_files", "manifests", "ecosystems", "automation", "required_checks"]:
            p.check(key in repo, f"org_matrix.json: {name}: missing {key}")
        license_name = repo.get("license")
        p.check(
            license_name in crl.LICENSE_FILES,
            f"org_matrix.json: {name}: unknown license {license_name!r}",
        )
        if license_name in crl.LICENSE_FILES:
            p.check(
                repo.get("license_files") == list(crl.LICENSE_FILES[license_name]),
                f"org_matrix.json: {name}: license_files must be {list(crl.LICENSE_FILES[license_name])} for {license_name}",
            )
            expected_gh = "MIT" if license_name == "MIT" else "CC-BY-4.0"
            p.check(
                repo.get("github_license") == expected_gh,
                f"org_matrix.json: {name}: github_license must be {expected_gh}",
            )
        for ecosystem in repo.get("ecosystems", []):
            p.check(ecosystem in ECOSYSTEMS, f"org_matrix.json: {name}: unknown ecosystem {ecosystem!r}")
        for item in repo.get("automation", []):
            p.check(item in AUTOMATION, f"org_matrix.json: {name}: unknown automation path {item!r}")
        p.check(
            "cla/ribose" in repo.get("required_checks", []),
            f"org_matrix.json: {name}: required_checks must include cla/ribose",
        )
    p.check(".github" in names, "org_matrix.json: the .github repository is missing")
    return matrix


def check_renovate(p: Problems, used: set[str]) -> None:
    base = REPO_ROOT / "templates" / "renovate"
    base_file = base / "renovate.json"
    if p.check(base_file.is_file(), "templates/renovate/renovate.json: missing"):
        data = json.loads(base_file.read_text(encoding="utf-8"))
        p.check(
            "github>riboseinc/renovate-config" in data.get("extends", []),
            "templates/renovate/renovate.json: must extend github>riboseinc/renovate-config",
        )
    for ecosystem in sorted(ECOSYSTEMS & used):
        path = base / RENOVATE_TEMPLATE[ecosystem]
        if not p.check(path.is_file(), f"templates/renovate/{RENOVATE_TEMPLATE[ecosystem]}: missing for {ecosystem}"):
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            p.check(False, f"templates/renovate/{path.name}: invalid JSON: {exc}")
            continue
        p.check(data.get("$schema") == "https://docs.renovatebot.com/renovate-schema.json", f"templates/renovate/{path.name}: missing $schema")
        p.check(
            "github>riboseinc/renovate-config" in data.get("extends", []),
            f"templates/renovate/{path.name}: must extend github>riboseinc/renovate-config",
        )
        managers = data.get("enabledManagers", [])
        if ecosystem != "github-actions":
            p.check(bool(managers), f"templates/renovate/{path.name}: enabledManagers missing")
        p.check("github-actions" in managers, f"templates/renovate/{path.name}: github-actions not in enabledManagers")


def check_dependabot_file(path: Path, label: str, p: Problems, expected_ecosystems: set[str]) -> None:
    try:
        data = load_yaml(path)
    except yaml.YAMLError as exc:
        p.check(False, f"{label}: invalid YAML: {exc}")
        return
    if not isinstance(data, dict):
        p.check(False, f"{label}: not a mapping")
        return
    p.check(data.get("version") == 2, f"{label}: version must be 2")
    updates = data.get("updates")
    if not isinstance(updates, list) or not updates:
        p.check(False, f"{label}: updates must be a non-empty list")
        return
    present = set()
    for update in updates:
        if not isinstance(update, dict):
            p.check(False, f"{label}: update entry is not a mapping")
            continue
        eco = update.get("package-ecosystem")
        present.add(eco)
        p.check(eco in ECOSYSTEMS, f"{label}: unknown package-ecosystem {eco!r}")
        p.check(bool(update.get("directory")), f"{label}: {eco}: directory missing")
        schedule = update.get("schedule") or {}
        p.check(bool(schedule.get("interval")), f"{label}: {eco}: schedule.interval missing")
        p.check("labels" not in update, f"{label}: {eco}: labels set (the org sets no labels)")
    for eco in sorted(expected_ecosystems):
        p.check(eco in present, f"{label}: missing package-ecosystem {eco!r}")


def check_dependabot(p: Problems, matrix: dict, used: set[str]) -> None:
    base = REPO_ROOT / "templates" / "dependabot"
    for ecosystem in sorted(ECOSYSTEMS & used):
        path = base / DEPENDABOT_TEMPLATE[ecosystem]
        if not p.check(path.is_file(), f"templates/dependabot/{DEPENDABOT_TEMPLATE[ecosystem]}: missing for {ecosystem}"):
            continue
        check_dependabot_file(path, f"templates/dependabot/{path.name}", p, {ecosystem})
    combined = base / "dependabot.yml"
    if p.check(combined.is_file(), "templates/dependabot/dependabot.yml: missing"):
        check_dependabot_file(combined, "templates/dependabot/dependabot.yml", p, ECOSYSTEMS)
    repo_dependabot = REPO_ROOT / ".github" / "dependabot.yml"
    if repo_dependabot.is_file():
        gh_repo = next((r for r in matrix["repos"] if r["name"] == ".github"), {})
        check_dependabot_file(
            repo_dependabot,
            ".github/dependabot.yml",
            p,
            set(gh_repo.get("ecosystems", [])),
        )
    else:
        p.check(False, ".github/dependabot.yml: missing for the .github repository")


def check_workflows(p: Problems) -> None:
    paths = sorted((REPO_ROOT / ".github" / "workflows").glob("*.yml"))
    ci = REPO_ROOT / "templates" / "ci" / "license.yml"
    if ci.is_file():
        paths.append(ci)
    for path in paths:
        text = path.read_text(encoding="utf-8")
        first = text.splitlines()[0] if text else ""
        p.check(
            first == "# SPDX-License-Identifier: MIT",
            f"{path.relative_to(REPO_ROOT)}: missing '# SPDX-License-Identifier: MIT' on the first line",
        )
        try:
            data = load_yaml(path)
        except yaml.YAMLError as exc:
            p.check(False, f"{path.relative_to(REPO_ROOT)}: invalid YAML: {exc}")
            continue
        p.check(isinstance(data, dict) and bool(data.get("jobs")), f"{path.relative_to(REPO_ROOT)}: no jobs")


def check_license_files(p: Problems) -> None:
    root = REPO_ROOT
    p.check((root / "LICENSE").is_file() and "Attribution 4.0 International" in (root / "LICENSE").read_text(encoding="utf-8"), "LICENSE: missing CC BY 4.0 text")
    p.check((root / "LICENSE-MIT").is_file() and "MIT License" in (root / "LICENSE-MIT").read_text(encoding="utf-8"), "LICENSE-MIT: missing MIT text")
    p.check((root / "NOTICE").is_file() and "SPDX-License-Identifier" in (root / "NOTICE").read_text(encoding="utf-8"), "NOTICE: missing SPDX identifier")
    mit = root / "templates" / "license" / "MIT.txt"
    p.check(mit.is_file() and "MIT License" in mit.read_text(encoding="utf-8"), "templates/license/MIT.txt: missing")
    for name in LICENSE_TEMPLATE_REPOS:
        path = root / "templates" / "license" / name / "NOTICE"
        if p.check(path.is_file(), f"templates/license/{name}/NOTICE: missing"):
            body = path.read_text(encoding="utf-8")
            p.check("CC-BY-4.0" in body and "SPDX-License-Identifier" in body, f"templates/license/{name}/NOTICE: no CC-BY-4.0 SPDX identifier")
    ci = root / "templates" / "ci" / "license.yml"
    p.check(ci.is_file(), "templates/ci/license.yml: missing")


def main() -> int:
    p = Problems()
    matrix = check_matrix(p)
    used = {eco for repo in matrix["repos"] for eco in repo.get("ecosystems", [])}
    check_renovate(p, used)
    check_dependabot(p, matrix, used)
    check_workflows(p)
    check_license_files(p)
    if p.items:
        print(f"validate_templates: {len(p.items)} problem(s)", file=sys.stderr)
        for item in p.items:
            print("  - " + item, file=sys.stderr)
        return 1
    print(f"ok: {len(matrix['repos'])} repositories, templates and workflows are consistent")
    return 0


if __name__ == "__main__":
    sys.exit(main())
