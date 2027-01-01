# Repository standards

These are the standards for every repository in the
[selagraph](https://github.com/selagraph) GitHub organization. This repository
(`selagraph/.github`) carries the organization-wide defaults that GitHub
applies to any repository that does not define its own file of that type; the
per-repository tracker at the end records where each repository stands and
the follow-ups that remain.

## Community health defaults

GitHub uses these files for any repository in the organization that does not
have its own file of that type:

| File | Purpose |
|---|---|
| [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) | Contributor Covenant 2.1, enforced by the maintainers |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Contribution flow, the Ribose CLA, commit conventions, licensing |
| [`GOVERNANCE.md`](GOVERNANCE.md) | Roles, decision process, the specification change (RFC) process, release and version decisions |
| [`SECURITY.md`](SECURITY.md) | Vulnerability reporting, the advisory process, scope per repository |
| [`SUPPORT.md`](SUPPORT.md) | Support channels, support SLA, supported versions, release cadence |
| [`.github/ISSUE_TEMPLATE/`](.github/ISSUE_TEMPLATE) | Bug report, feature request and specification change (RFC) forms, and their configuration |
| [`.github/PULL_REQUEST_TEMPLATE.md`](.github/PULL_REQUEST_TEMPLATE.md) | Pull request checklist |
| [`profile/README.md`](profile/README.md) | Organization profile shown at [github.com/selagraph](https://github.com/selagraph) |

Rules of the defaults:

- **Precedence.** A repository's own file of a type takes precedence for that
  repository. Within a repository, GitHub checks the `.github/` folder, then
  the root, then `docs/`.
- **Issue templates are all-or-nothing.** A repository that defines its own
  `.github/ISSUE_TEMPLATE` (forms or `config.yml`) replaces this repository's
  default templates completely.
- **LICENSE cannot be defaulted.** Every repository must carry its own
  `LICENSE` file; GitHub does not use a license from the `.github` repository
  for other repositories.
- **Repository-specific guides win.** A repository's own `CONTRIBUTING.md`,
  `SECURITY.md` or `README` governs that repository, but must not weaken the
  CLA, the code of conduct or the security-reporting channel.

## Licensing

- **License.** Selagraph code is licensed under the MIT License (SPDX:
  `MIT`), Copyright (c) 2026 Ribose Inc. `tree-sitter-selagraph` and
  `vscode-selagraph` name the Selagraph maintainers in their `LICENSE`. The
  `LICENSE` file of each repository is authoritative.
- **Every repository carries a `LICENSE` file** at its root, and the GitHub
  license detection should show MIT.
- **Package metadata declares the license:**
  - Rust: `license = "MIT"` in `Cargo.toml` (workspace inheritance:
    `license.workspace = true`);
  - Python: `license = { text = "MIT" }` in `pyproject.toml`;
  - Ruby: `spec.license = "MIT"` in the gemspec (and `license = "MIT"` in the
    native extension's `Cargo.toml`);
  - npm and VS Code: `"license": "MIT"` in `package.json`.
- **SPDX headers.** New source files carry
  `SPDX-License-Identifier: MIT` where a repository adopts SPDX headers
  (recommended for all code repositories; none use them today).
- **No license changes without the owner.** A repository's license and
  copyright notice are the owner's decision; repositories that still lack a
  `LICENSE` are listed in the tracker for that decision.

## Contributing and security pointers

- Every repository inherits `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`,
  `SECURITY.md` and `SUPPORT.md` from this repository.
- A repository whose gates differ from the org-wide flow (engine, runtimes,
  tools, models, testsuite, specifications, website) carries its own
  `CONTRIBUTING.md` with its setup and gates, and keeps the CLA section and
  links to the org-wide policies.
- A repository carries a `SECURITY.md` that either points to
  [SECURITY.md](SECURITY.md) or states the repository's own policy (as
  `selagraph-rs` does for the engine security model).
- Every repository that publishes packages states where they are published
  and how releases are made, in its `README` or its `CONTRIBUTING.md`.

## Issues, pull requests and commits

- **Issue templates.** The org-wide forms are used for bugs, features and
  specification changes. A repository with its own `.github/ISSUE_TEMPLATE`
  replaces them all. A template must not set a label that does not exist in
  the repositories it is used in (the org forms set no labels).
- **Pull requests only.** No one commits directly to `main`; every change
  goes through a pull request, with the org-wide PR template filled in.
- **Review and checks.** A pull request merges after maintainer approval and
  with all required checks green. Branch protection on `main` requires at
  least the `cla/ribose` check, a pull request review and the repository's CI
  checks.
- **Auto-merge.** Where the `auto-merge` workflow is installed
  (`selagraph-rs`), a pull request labelled `auto-merge` merges itself once
  approved and green (squash merge).
- **Conventional commits.** Commit and PR titles use
  [Conventional Commits](https://www.conventionalcommits.org/):
  `<type>(<scope>): <subject>`, with `feat`, `fix`, `docs`, `refactor`,
  `test`, `chore`, `perf`, `ci`; breaking changes are `feat!:` or `fix!:`.
- **No AI attribution.** No AI or tool attribution trailers or footers in
  commits, pull requests, issues, code or documentation — no `Co-authored-by:`
  for a tool, no "Generated with ..." or "AI-assisted" text, no attribution
  emoji.
- **Commit identity.** Commits carry the author's real identity. Automation
  commits under a real, CLA-covered identity (the repository owner's) or a
  platform-native identity (such as `github-actions[bot]`); never a made-up
  `user.name`/`user.email`. Automation commits stay off feature-branch pull
  request history, and PR commits carry only the human author.
- **Release ownership.** Tags, releases and publishes are made only by the
  release workflows, at the version the owner decides
  ([GOVERNANCE.md](GOVERNANCE.md)).

## Release, CLA and contributor automation

- **CLA.** The Ribose CLA covers every Ribose GitHub organization, including
  `selagraph`. Sign at <https://cla.ribose.com/icla>, or comment
  `@ribose-cla agree` on the pull request; corporate coverage is managed at
  <https://cla.ribose.com/organizations>. The `cla/ribose` check reports the
  state.
- **Trusted publishing.** Published packages use each registry's trusted
  publishing (GitHub Actions OIDC): crates.io (`selagraph-rs`), PyPI
  (`selagraph-py`, environment `pypi`), RubyGems (`selagraph-ruby`,
  environment `rubygems`) and npm (`selagraph-ts`, environment `npm`). No
  long-lived publish tokens are stored.
- **Release workflows.**

| Repository | Workflows | Publishing / deployment |
|---|---|---|
| `selagraph-rs` | `ci.yml`, `auto-merge.yml`, `release.yml` (release-plz), `release-binary.yml`, `wasm-release.yml`, `docs.yml` | crates.io (`selagraph`, `selagraph-cli`), GitHub release and tags, CLI binaries (Linux, macOS, Windows), `selagraph.wasm` and `selagraph-cli.wasm`, rustdoc to GitHub Pages, `selagraph-rs-update` dispatch to the website |
| `selagraph-py` | `ci.yml`, `release.yml` | PyPI trusted publishing from a published GitHub release or manual dispatch; builds the C ABI from `selagraph-rs` and bundles the platform library |
| `selagraph-ruby` | `ci.yml`, `release.yml` | RubyGems trusted publishing from a published GitHub release or manual dispatch; source gem and `x86_64-linux` platform gem |
| `selagraph-ts` | `ci.yml`, `release.yml` | npm trusted publishing from a published GitHub release or manual dispatch; builds and vendors the wasm engine |
| `testsuite` | `ci.yml` | validation only (`tools/validate.py`) |
| `tree-sitter-selagraph` | `ci.yml` | no publish workflow |
| `vscode-selagraph` | `ci.yml` | packages the `.vsix` artifact; no publish workflow |
| `docs` | `generate.yml` | Metanorma site built and deployed to GitHub Pages |
| `selagraph.github.io` | `build_deploy.yml` | Astro site built and deployed to GitHub Pages; triggered by push, pull request, dispatch and the `selagraph-rs-update` repository dispatch |
| `selagraph-models` | none | — (follow-up: CI) |
| `selagraph` | none | — |
| `.github` | none | — |

- **Docs trigger.** The engine release workflow sends the
  `selagraph-rs-update` repository dispatch to `selagraph.github.io` through
  the `SELAGRAPH_CI_PAT_TOKEN` secret when it is set.

## Dependency automation and security settings

- **Renovate is preferred.** A repository has a `renovate.json`:

  ```json
  {
    "$schema": "https://docs.renovatebot.com/renovate-schema.json",
    "extends": ["github>riboseinc/renovate-config"]
  }
  ```

  `selagraph-rs` extends `github>parsanol/renovate-config`, which in turn
  extends the Ribose preset. Dependabot (`.github/dependabot.yml`) is an
  acceptable alternative where Renovate is not enabled.
- **Cover the repository's ecosystems:** `cargo`, `pip`/`pyproject`,
  `bundler`, `npm`, and `github-actions` (workflow action versions). A
  repository with no third-party package dependencies still tracks its
  GitHub Actions versions and toolchain pins.
- **Security settings** to enable per repository (organization admin
  decision): GitHub private vulnerability reporting, Dependabot security
  updates, and secret scanning with push protection.
- **Branch protection** on `main`: require the `cla/ribose` check, a pull
  request review, and the repository's CI checks; disallow force pushes and
  direct pushes.

## Checklist for a new repository

- [ ] `LICENSE` (MIT, SPDX `MIT`) and the license field in every package
      manifest.
- [ ] `README` stating what the repository is and where it is published.
- [ ] `CONTRIBUTING.md` if the repository's setup or gates differ from the
      org-wide flow.
- [ ] `SECURITY.md` pointing to [SECURITY.md](SECURITY.md), or its own policy.
- [ ] `ci.yml` running the repository's gates (format, lint, tests, docs,
      typos).
- [ ] `release.yml` if the repository publishes packages, using trusted
      publishing.
- [ ] `renovate.json` (or `.github/dependabot.yml`) covering its ecosystems
      and GitHub Actions.
- [ ] Branch protection on `main` (`cla/ribose`, review, required checks).
- [ ] Private vulnerability reporting, Dependabot security updates and secret
      scanning enabled.
- [ ] Conventional commits, no AI attribution, no fabricated commit
      identities.

## Per-repository follow-up tracker

State at 2027-01-01. Update this table as items are completed. Every
follow-up is made by a pull request to the repository concerned.

| Repository | LICENSE / metadata | Own CONTRIBUTING | Own SECURITY | Dependency automation | Branch protection | CI |
|---|---|---|---|---|---|---|
| [`selagraph-rs`](https://github.com/selagraph/selagraph-rs) | MIT; Cargo `license = "MIT"` | yes | yes | `renovate.json` (Ribose preset via parsanol) | no | yes |
| [`selagraph-py`](https://github.com/selagraph/selagraph-py) | MIT; pyproject `license = { text = "MIT" }` | org default only | org default only | no | no | yes |
| [`selagraph-ruby`](https://github.com/selagraph/selagraph-ruby) | MIT; gemspec and native Cargo `license = "MIT"` | org default only | org default only | no | no | yes |
| [`selagraph-ts`](https://github.com/selagraph/selagraph-ts) | MIT; package.json `"license": "MIT"` | org default only | org default only | no | no | yes |
| [`selagraph-models`](https://github.com/selagraph/selagraph-models) | MIT; no package manifest | org default only | org default only | no (none needed for the data; test tooling is Python) | no | no workflow |
| [`testsuite`](https://github.com/selagraph/testsuite) | no `LICENSE` | org default only | org default only | no | no | yes |
| [`tree-sitter-selagraph`](https://github.com/selagraph/tree-sitter-selagraph) | MIT (Selagraph maintainers); package.json and Cargo.toml `MIT` | org default only | org default only | no | no | yes |
| [`vscode-selagraph`](https://github.com/selagraph/vscode-selagraph) | MIT (Selagraph maintainers); package.json `"license": "MIT"` | org default only | org default only | no | no | yes |
| [`docs`](https://github.com/selagraph/docs) | no `LICENSE` | org default only | org default only | no | no | yes (`generate`) |
| [`selagraph.github.io`](https://github.com/selagraph/selagraph.github.io) | no `LICENSE` | org default only | org default only | no | yes (`cla/ribose`) | yes (`build_deploy`) |
| [`selagraph`](https://github.com/selagraph/selagraph) | no `LICENSE` | org default only | org default only | no | yes (`cla/ribose`) | no workflow |
| [`.github`](https://github.com/selagraph/.github) | no `LICENSE` | yes | yes (this change) | not applicable | yes (`cla/ribose`) | no workflow |

### Cross-cutting follow-ups

- [ ] Enable GitHub private vulnerability reporting on all public repositories
      (disabled everywhere today).
- [ ] Enable Dependabot security updates and secret scanning (with push
      protection) on all public repositories (disabled everywhere today).
- [ ] Add branch protection to the repositories without it:
      `selagraph-rs`, `selagraph-py`, `selagraph-ruby`, `selagraph-ts`,
      `selagraph-models`, `testsuite`, `tree-sitter-selagraph`,
      `vscode-selagraph`, `docs` — require `cla/ribose`, a PR review and the
      repository's CI checks.
- [ ] Add `LICENSE` to `docs`, `testsuite`, `selagraph`,
      `selagraph.github.io` and `.github` (owner decision on license and
      copyright holder; the specification and data repositories may need a
      different license from the code repositories).
- [ ] Decide the SPDX-header convention (`SPDX-License-Identifier: MIT`) and
      apply it across source files (none use them today).
- [ ] Optionally create a `selagraph/renovate-config` organization preset
      extending `github>riboseinc/renovate-config` (the `parsanol` preset that
      `selagraph-rs` uses lives in another organization).

### Dependency automation follow-ups

- [ ] `selagraph-py`: `renovate.json` or `.github/dependabot.yml` for `pip`
      (`pyproject.toml`, `setup.py`) and `github-actions`.
- [ ] `selagraph-ruby`: for `bundler` (`Gemfile`, gemspec), `cargo`
      (`ext/selagraph_native/Cargo.toml`) and `github-actions`.
- [ ] `selagraph-ts`: for `npm` and `github-actions` (the package has no
      third-party dependencies today).
- [ ] `tree-sitter-selagraph`: for `npm`, `cargo` and `github-actions`.
- [ ] `vscode-selagraph`: for `npm` and `github-actions`.
- [ ] `docs`: for `bundler` (`Gemfile`: `metanorma-cli`, `metanorma-ribose`)
      and `github-actions`.
- [ ] `selagraph.github.io`: for `npm` and `github-actions`.
- [ ] `testsuite`: add a requirements file for the validator
      (`pyyaml`, `jsonschema`) and automate `pip` and `github-actions`.
- [ ] `selagraph-models`: add a `ci.yml` running `tests/verify_registry.py`
      (needs `pyyaml`), and automate `github-actions`.
- [ ] `selagraph` and `.github`: track GitHub Actions versions once
      workflows are added.

### Repository guide and policy follow-ups

- [ ] `selagraph-rs`: point the Code of Conduct reference in
      `CONTRIBUTING.md` at the org-wide
      [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) (it still names the Rust Code
      of Conduct).
- [ ] `selagraph-py`, `selagraph-ruby`, `selagraph-ts`: add a short
      `CONTRIBUTING.md` (build, test and release gates) and a `SECURITY.md`
      pointer to the org policy (the org defaults already apply).
- [ ] `selagraph-models`: add a `CONTRIBUTING.md` (registry layout, checksum
      verification, fixture rules) and a `SECURITY.md` pointer.
- [ ] `testsuite`: add a `CONTRIBUTING.md` (case format, schema, validation)
      and a `SECURITY.md` pointer.
- [ ] `tree-sitter-selagraph` and `vscode-selagraph`: add a `CONTRIBUTING.md`
      and a `SECURITY.md` pointer; decide whether a publish workflow
      (npm/crates.io, VS Code Marketplace) is wanted.
- [ ] `docs`: add a `CONTRIBUTING.md` (Metanorma build, the specification
      change process, edition and archive rules) and a `SECURITY.md` pointer.
- [ ] `selagraph.github.io`: add a `CONTRIBUTING.md` and a `SECURITY.md`
      pointer; add the site checks to the required status checks.
- [ ] `selagraph`: add a `CONTRIBUTING.md` for the reference corpus
      (`rice.sel`, `sample.sel`) and a `SECURITY.md` pointer.
- [ ] `.github`: add the org repository's own `LICENSE` if the owner wants
      one for the community health files.
