# Renovate templates

Renovate is the preferred dependency-automation tool for the Selagraph
repositories. Every template extends the Ribose preset
`github>riboseinc/renovate-config` and is a complete `renovate.json` to copy
to the repository root and adapt to the repository's ecosystems.

Renovate detects the ecosystems from the files present (`Cargo.toml`,
`Gemfile`, `pyproject.toml`, `package.json`, `.github/workflows/*.yml`). The
templates list the ecosystem's managers in `enabledManagers` so the repository
records which ecosystems it covers; for a repository with several ecosystems,
either use the base `renovate.json` (all managers auto-detected) or copy one
template and list all of its managers.

| File | Ecosystems | Managers |
|---|---|---|
| `renovate.json` | any (auto-detect) | all managers of the files present |
| `cargo.json` | cargo, github-actions | `cargo`, `github-actions` |
| `python.json` | pip / pyproject, github-actions | `pep621`, `pip_requirements`, `pip_setup`, `setup-cfg`, `github-actions` |
| `bundler.json` | bundler, github-actions | `bundler`, `github-actions` |
| `npm.json` | npm, github-actions | `npm`, `github-actions` |
| `github-actions.json` | github-actions | `github-actions` |

## Which template for which repository

The ecosystems per repository are recorded in `scripts/org_matrix.json`.

| Repository | Ecosystems | Template |
|---|---|---|
| `selagraph-rs` | cargo, github-actions | keep its existing `renovate.json` (`github>parsanol/renovate-config`, which extends the Ribose preset) |
| `selagraph-py` | pip, github-actions | `python.json` |
| `selagraph-ruby` | bundler, cargo, github-actions | base `renovate.json`, or `enabledManagers` `["bundler", "cargo", "github-actions"]` |
| `selagraph-ts` | npm, github-actions | `npm.json` |
| `selagraph-models` | pip, github-actions | `python.json` (add the requirements file for the Python test tooling first) |
| `testsuite` | pip, github-actions | `python.json` (add the validator requirements file first) |
| `tree-sitter-selagraph` | npm, cargo, github-actions | base `renovate.json`, or `enabledManagers` `["npm", "cargo", "github-actions"]` |
| `vscode-selagraph` | npm, github-actions | `npm.json` |
| `docs` | bundler, pip, github-actions | base `renovate.json`, or `enabledManagers` `["bundler", "pep621", "pip_requirements", "github-actions"]` |
| `selagraph.github.io` | npm, github-actions | `npm.json` |
| `selagraph` | none | none until workflows or dependencies are added |
| `.github` | github-actions | `github-actions.json` (this repository carries `.github/dependabot.yml` instead) |

## Adding it to a repository

Each repository is a separate pull request. Stage the file by explicit path,
verify what is staged, and write the PR body to a file (HTML backticks in an
inline body are shell command substitution).

```sh
cp <path-to>/selagraph/.github/templates/renovate/<template>.json renovate.json
git add renovate.json
git diff --cached --name-only
git commit -m "chore: add Renovate configuration"
git push -u origin feat/renovate
gh pr create --repo selagraph/<repo> --title "chore: add Renovate configuration" \
  --body-file /tmp/pr-body.md
```

Renovate must be enabled on the repository for the configuration to take
effect. Where Renovate is not enabled, use the Dependabot templates in
`../dependabot/`.
