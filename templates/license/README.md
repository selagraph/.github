# License templates

Prepared license files for the Selagraph repositories whose `LICENSE` files
are still to be added, per the license matrix in `selagraph/docs` NOTICE and
`selagraph/.github` NOTICE. The license and the copyright holder are the
owner's decision; confirm them before a repository's files are added. In each
repository the `LICENSE` file is authoritative.

## Files

| Repository | License (SPDX) | Files to add |
|---|---|---|
| `selagraph/selagraph` | CC-BY-4.0 (content), MIT (code) | `LICENSE` (copy `../../LICENSE`), `LICENSE-MIT` (copy `../../LICENSE-MIT`), `NOTICE` (copy `selagraph/NOTICE`) |
| `selagraph/selagraph.github.io` | CC-BY-4.0 (content), MIT (code) | `LICENSE` (copy `../../LICENSE`), `LICENSE-MIT` (copy `../../LICENSE-MIT`), `NOTICE` (copy `selagraph.github.io/NOTICE`) |
| `selagraph/testsuite` | CC-BY-4.0 | `LICENSE` (copy `../../LICENSE`), `NOTICE` (copy `testsuite/NOTICE`) |

`../../LICENSE` is the full Creative Commons Attribution 4.0 International
legal text (SPDX `CC-BY-4.0`). `../../LICENSE-MIT` is the MIT License with
`Copyright (c) 2026-2027 Selagraph maintainers`. `MIT.txt` is the MIT text for
a new code repository; existing code repositories carry their own `LICENSE`
(`selagraph-rs`, `selagraph-py`, `selagraph-ruby`, `selagraph-ts` and
`selagraph-models` use `Copyright (c) 2026 Ribose Inc.`;
`tree-sitter-selagraph` and `vscode-selagraph` name the Selagraph
maintainers).

## Adding the files to a repository

Each repository is a separate change, made by a pull request in that
repository. Never commit to `main` directly, never use `git add -A`, and never
add AI-attribution trailers.

```sh
git clone git@github.com:selagraph/<repo>.git
cd <repo>
git checkout -b feat/license

# selagraph/selagraph or selagraph/selagraph.github.io
cp <path-to>/selagraph/.github/LICENSE LICENSE
cp <path-to>/selagraph/.github/LICENSE-MIT LICENSE-MIT
cp <path-to>/selagraph/.github/templates/license/<repo>/NOTICE NOTICE

# selagraph/testsuite
cp <path-to>/selagraph/.github/LICENSE LICENSE
cp <path-to>/selagraph/.github/templates/license/testsuite/NOTICE NOTICE

# stage explicit paths only, then verify what is staged
git add LICENSE NOTICE            # plus LICENSE-MIT where listed, plus package.json for the site
git diff --cached --name-only
git commit -m "docs: add LICENSE and NOTICE"
git push -u origin feat/license
```

Write the pull request body to a file and pass it with `--body-file`:

```sh
gh pr create --repo selagraph/<repo> --title "docs: add LICENSE and NOTICE" \
  --body-file /tmp/pr-body.md
```

For `selagraph.github.io`, also add `"license": "MIT"` to `package.json` (the
site code is MIT; the website content is CC BY 4.0, see NOTICE).

After the pull request merges, run
`python3 scripts/check_org_licenses.py --github --strict` from this repository
and update the tracker in `REPO_STANDARDS.md`.

## The org license gate

Every repository can also run the reusable license check: copy
`templates/ci/license.yml` to `.github/workflows/license.yml` in the
repository and set `license` and `manifests` for the repository (the values
are in `scripts/org_matrix.json`). Locally:

```sh
python3 scripts/check_repo_license.py --repo-dir ../<repo> --license MIT --manifests "Cargo.toml"
```
