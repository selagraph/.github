# SPDX-License-Identifier: MIT
"""Check one Selagraph repository's license files and license metadata.

The license matrix this checks against is in ``NOTICE`` and in
``scripts/org_matrix.json``.

Usage:
  check_repo_license.py --repo-dir DIR --license MIT|CC-BY-4.0|CC-BY-4.0+MIT
                        [--manifests "Cargo.toml package.json"]
  check_repo_license.py --self [--repo-dir DIR]

With ``--self`` the repository is checked as the selagraph/.github repository
itself: the dual CC-BY-4.0/MIT files, the README license section, the SPDX
headers of scripts and workflows, and the NOTICE license matrix.

Exit status is 0 when the repository passes and 1 when a problem is found.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

# Expected files and the strings each must contain, by license value.
LICENSE_FILES = {
    "MIT": {
        "LICENSE": ["MIT License"],
    },
    "CC-BY-4.0": {
        "LICENSE": ["Attribution 4.0 International"],
        "NOTICE": ["SPDX-License-Identifier"],
    },
    "CC-BY-4.0+MIT": {
        "LICENSE": ["Attribution 4.0 International"],
        "LICENSE-MIT": ["MIT License"],
        "NOTICE": ["SPDX-License-Identifier"],
    },
}

LICENSE_VALUES = sorted(LICENSE_FILES)


class Problems:
    def __init__(self) -> None:
        self.items: list[str] = []

    def check(self, condition: bool, message: str) -> bool:
        if not condition:
            self.items.append(message)
        return condition


def check_license_files(root: Path, license_name: str, p: Problems) -> None:
    expected = LICENSE_FILES[license_name]
    for name, needles in expected.items():
        path = root / name
        if not p.check(path.is_file(), f"{name}: missing (expected for {license_name})"):
            continue
        body = path.read_text(encoding="utf-8")
        for needle in needles:
            p.check(needle in body, f"{name}: expected {needle!r}")
        if name == "NOTICE":
            p.check(
                "CC-BY-4.0" in body or "MIT" in body,
                "NOTICE: no SPDX license identifier (CC-BY-4.0 or MIT)",
            )
        if name == "LICENSE" and license_name == "MIT":
            p.check(
                "MIT License" in body or "Permission is hereby granted" in body,
                "LICENSE: MIT text missing",
            )
    # Report stale extra license files that contradict the matrix.
    for extra in ["LICENSE.md", "COPYING", "LICENSE-APACHE"]:
        if (root / extra).exists():
            p.check(False, f"{extra}: unexpected license file; the matrix expects {sorted(expected)}")


def check_manifest_text(manifest: str, text: str, p: Problems) -> None:
    suffix = Path(manifest).suffix
    if suffix == ".json":
        try:
            data = json.loads(text)
        except json.JSONDecodeError as exc:
            p.check(False, f"{manifest}: invalid JSON: {exc}")
            return
        value = data.get("license")
        p.check(value == "MIT", f"{manifest}: license is {value!r}, expected 'MIT'")
    elif suffix == ".gemspec":
        p.check(
            bool(re.search(r"""license\s*=\s*["']MIT["']""", text)),
            f'{manifest}: expected license = "MIT"',
        )
    elif suffix == ".toml":
        found = False
        for line in text.splitlines():
            m = re.match(r"\s*license\s*=\s*(.+?)\s*(?:#.*)?$", line)
            if m and ("MIT" in m.group(1) or m.group(1).strip() == "true"):
                found = True
        if not found:
            # workspace-inherited manifests are checked at the workspace root
            found = bool(re.search(r"license\.workspace\s*=\s*true", text))
        p.check(found, f'{manifest}: expected license = "MIT"')
    else:
        p.check("MIT" in text, f"{manifest}: expected an MIT license declaration")


def check_manifest(root: Path, manifest: str, p: Problems) -> None:
    path = root / manifest
    if not p.check(path.is_file(), f"{manifest}: missing manifest"):
        return
    check_manifest_text(manifest, path.read_text(encoding="utf-8"), p)


def check_self(root: Path, p: Problems) -> None:
    check_license_files(root, "CC-BY-4.0+MIT", p)

    readme = root / "README.md"
    if p.check(readme.is_file(), "README.md: missing"):
        body = readme.read_text(encoding="utf-8")
        for needle in ["CC-BY-4.0", "MIT", "SPDX", "NOTICE"]:
            p.check(needle in body, f"README.md: license section missing {needle!r}")

    notice = root / "NOTICE"
    if notice.is_file():
        body = notice.read_text(encoding="utf-8")
        matrix = json.loads((HERE / "org_matrix.json").read_text(encoding="utf-8"))
        for repo in matrix["repos"]:
            name = repo["name"]
            p.check(
                name in body or f"selagraph/{name}" in body,
                f"NOTICE: license matrix does not name {name}",
            )

    for script in sorted((root / "scripts").glob("*.py")):
        first = script.read_text(encoding="utf-8").splitlines()[0] if script.exists() else ""
        p.check(
            first == "# SPDX-License-Identifier: MIT",
            f"{script.relative_to(root)}: missing '# SPDX-License-Identifier: MIT'",
        )
    for workflow in sorted((root / ".github" / "workflows").glob("*.yml")):
        first = workflow.read_text(encoding="utf-8").splitlines()[0] if workflow.exists() else ""
        p.check(
            first == "# SPDX-License-Identifier: MIT",
            f"{workflow.relative_to(root)}: missing '# SPDX-License-Identifier: MIT'",
        )


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repo-dir", default=".", help="repository checkout to check")
    parser.add_argument("--license", choices=LICENSE_VALUES, help="expected license of the repository")
    parser.add_argument(
        "--manifests",
        default="",
        help="space- or comma-separated manifests that must declare license = MIT",
    )
    parser.add_argument(
        "--self",
        action="store_true",
        help="check the selagraph/.github repository itself",
    )
    args = parser.parse_args(argv)

    root = Path(args.repo_dir).resolve()
    p = Problems()
    if args.self:
        check_self(root, p)
    else:
        if not args.license:
            parser.error("--license is required unless --self is given")
        check_license_files(root, args.license, p)
        for manifest in re.split(r"[\s,]+", args.manifests.strip()):
            if manifest:
                check_manifest(root, manifest, p)

    if p.items:
        print(f"check_repo_license: {len(p.items)} problem(s) in {root}", file=sys.stderr)
        for item in p.items:
            print("  - " + item, file=sys.stderr)
        return 1
    print(f"ok: license files{' and metadata' if not args.self else ', SPDX headers and matrix'} are consistent ({root})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
