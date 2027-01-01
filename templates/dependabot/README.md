# Dependabot templates

Dependabot is the acceptable alternative to Renovate (the preferred tool, see
`../renovate/`) where Renovate is not enabled. Each per-ecosystem file is a
complete `.github/dependabot.yml` for one ecosystem; `dependabot.yml` is the
combined file for a repository with several ecosystems — copy it and keep the
entries the repository uses.

Every template uses the conventional-commit prefix `chore` (with the `deps`
scope), weekly updates on Monday, grouped minor and patch updates, and no
labels (the organization forms set no labels that do not exist in the
repositories).

| File | `package-ecosystem` | Files it reads |
|---|---|---|
| `cargo.yml` | `cargo` | `Cargo.toml`, `Cargo.lock` |
| `pip.yml` | `pip` | `requirements.txt`, `pyproject.toml`, `setup.py` |
| `bundler.yml` | `bundler` | `Gemfile`, `Gemfile.lock`, gemspec |
| `npm.yml` | `npm` | `package.json`, `package-lock.json` |
| `github-actions.yml` | `github-actions` | `.github/workflows/*.yml` |
| `dependabot.yml` | all five | the entries of the ecosystems the repository uses |

## Which template for which repository

The ecosystems per repository are recorded in `scripts/org_matrix.json`.

| Repository | Entries | Notes |
|---|---|---|
| `selagraph-rs` | keep its `renovate.json` | Renovate is configured |
| `selagraph-py` | `pip`, `github-actions` | directory `/` (`pyproject.toml`, `setup.py`) |
| `selagraph-ruby` | `bundler` (`/`), `cargo` (`/ext/selagraph_native`), `github-actions` | the native extension crate is in `ext/selagraph_native` |
| `selagraph-ts` | `npm` (`/`), `github-actions` | the package has no third-party dependencies today; the entry comes into effect when one is added |
| `selagraph-models` | `pip`, `github-actions` | add a requirements file for the Python test tooling (`pyyaml`) and point `directory` at it |
| `testsuite` | `pip`, `github-actions` | add `requirements.txt` for the validator (`pyyaml`, `jsonschema`) and point `directory` at it |
| `tree-sitter-selagraph` | `npm` (`/`), `cargo` (`/`), `github-actions` | |
| `vscode-selagraph` | `npm` (`/`), `github-actions` | |
| `docs` | `bundler` (`/`), `pip` (`/tools`), `github-actions` | the Python tooling is `tools/requirements.txt` |
| `selagraph.github.io` | `npm` (`/`), `github-actions` | check whether `selagraph-org/` also carries a `package.json` and add an entry for it if so |
| `selagraph` | none | no dependencies or workflows yet |
| `.github` | `github-actions` | this repository already carries `.github/dependabot.yml` |

## Adding it to a repository

Each repository is a separate pull request.

```sh
mkdir -p .github
cp <path-to>/selagraph/.github/templates/dependabot/<file>.yml .github/dependabot.yml
git add .github/dependabot.yml
git diff --cached --name-only
git commit -m "chore: add Dependabot configuration"
git push -u origin feat/dependabot
gh pr create --repo selagraph/<repo> --title "chore: add Dependabot configuration" \
  --body-file /tmp/pr-body.md
```

When several ecosystems are needed, start from the combined `dependabot.yml`
and delete the entries the repository does not use.
