# Governance templates

Ready-to-copy files for the per-repository governance items of
`selagraph/.github#3`, kept in one repository and applied by pull request in
each repository concerned.

| Directory | What it contains |
|---|---|
| [`renovate/`](renovate/README.md) | Renovate `renovate.json` templates for the `cargo`, `pip`, `bundler`, `npm` and `github-actions` ecosystems |
| [`dependabot/`](dependabot/README.md) | Dependabot `.github/dependabot.yml` templates for the `cargo`, `pip`, `bundler`, `npm` and `github-actions` ecosystems, and the combined file |
| [`license/`](license/README.md) | Prepared `NOTICE` files for `selagraph/selagraph`, `selagraph/selagraph.github.io` and `selagraph/testsuite`, the MIT template, and the exact steps to add the files |
| [`ci/license.yml`](ci/license.yml) | Caller workflow for the reusable license check in `.github/workflows/license-check.yml` |

The machine-readable source of truth for the repositories' licenses,
ecosystems, manifests and required branch-protection checks is
[`../scripts/org_matrix.json`](../scripts/org_matrix.json); the templates are
checked against it by [`../scripts/validate_templates.py`](../scripts/validate_templates.py).

The license values and files, per repository:

| Repository | `license` | `manifests` | License files |
|---|---|---|---|
| `selagraph-rs` | `MIT` | `Cargo.toml` | `LICENSE` |
| `selagraph-py` | `MIT` | `pyproject.toml` | `LICENSE` |
| `selagraph-ruby` | `MIT` | `selagraph.gemspec`, `ext/selagraph_native/Cargo.toml` | `LICENSE` |
| `selagraph-ts` | `MIT` | `package.json` | `LICENSE` |
| `selagraph-models` | `MIT` | — | `LICENSE` |
| `testsuite` | `CC-BY-4.0` | — | `LICENSE`, `NOTICE` |
| `tree-sitter-selagraph` | `MIT` | `package.json`, `Cargo.toml` | `LICENSE` |
| `vscode-selagraph` | `MIT` | `package.json` | `LICENSE` |
| `docs` | `CC-BY-4.0+MIT` | — | `LICENSE`, `LICENSE-MIT`, `NOTICE` |
| `selagraph.github.io` | `CC-BY-4.0+MIT` | `package.json` | `LICENSE`, `LICENSE-MIT`, `NOTICE` |
| `selagraph` | `CC-BY-4.0+MIT` | — | `LICENSE`, `LICENSE-MIT`, `NOTICE` |
| `.github` | `CC-BY-4.0+MIT` | — | `LICENSE`, `LICENSE-MIT`, `NOTICE` |

`selagraph.github.io` does not declare `"license": "MIT"` in `package.json`
today; the template for that repository adds it with the license files.
