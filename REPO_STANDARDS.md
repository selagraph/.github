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

Supporting governance files in this repository (not GitHub defaults):
[`LICENSE`](LICENSE) and [`LICENSE-MIT`](LICENSE-MIT) (the dual license of
this repository), [`NOTICE`](NOTICE) (attribution and the license matrix),
[`ORG_SETTINGS.md`](ORG_SETTINGS.md) (the branch-protection and
security-settings checklist and state), [`scripts/`](scripts) (the
organization audit and settings scripts), and
[`templates/`](templates/README.md) (Renovate, Dependabot, license and CI
templates for the other repositories).

## Licensing

The license matrix (also recorded in [`NOTICE`](NOTICE) and in the
`selagraph/docs` NOTICE) is:

| License (SPDX) | Repositories | Content |
|---|---|---|
| `MIT` | `selagraph-rs`, `selagraph-py`, `selagraph-ruby`, `selagraph-ts`, `selagraph-models`, `tree-sitter-selagraph`, `vscode-selagraph` | code repositories |
| `CC-BY-4.0` | `testsuite` | the conformance suite |
| `CC-BY-4.0` (content), `MIT` (code) | `docs`, `selagraph`, `selagraph.github.io`, `.github` | specifications, reference corpus, website, organization health files |

- **License files.** Every repository carries its own `LICENSE` at its root
  (GitHub does not use a license from the `.github` repository for other
  repositories). A dual-licensed repository carries `LICENSE` (CC BY 4.0),
  `LICENSE-MIT` (MIT) and `NOTICE` (attribution and the matrix row);
  `testsuite` carries `LICENSE` (CC BY 4.0) and `NOTICE`. The `LICENSE` file
  of each repository is authoritative, and GitHub license detection should
  show `CC-BY-4.0` (dual-licensed repositories and `testsuite`) or `MIT` (the
  code repositories).
- **Package metadata declares the license:**
  - Rust: `license = "MIT"` in `Cargo.toml` (workspace inheritance:
    `license.workspace = true`);
  - Python: `license = { text = "MIT" }` in `pyproject.toml`;
  - Ruby: `spec.license = "MIT"` in the gemspec (and `license = "MIT"` in the
    native extension's `Cargo.toml`);
  - npm and VS Code: `"license": "MIT"` in `package.json` (the website's
    `package.json` declares `"license": "MIT"` for the site code).
- **SPDX headers.** `docs` marks its specification sources, generated Markdown
  (CC-BY-4.0) and its tools (MIT); `.github` marks every script under
  `scripts/` and every workflow under `.github/workflows/`
  (`# SPDX-License-Identifier: MIT`). The SPDX-header convention for the code
  repositories is still open; none of them uses headers today.
- **License files still to add — owner confirms the license and copyright
  holder before adding.** `selagraph`, `selagraph.github.io` and `testsuite`
  do not carry their license files yet; the prepared files and the exact
  steps are in [`templates/license/`](templates/license/README.md).
  `.github` adds `LICENSE`, `LICENSE-MIT` and `NOTICE` in selagraph/.github#3.
- **No license changes without the owner.** A repository's license and
  copyright notice are the owner's decision.
- **The organization license gate.** `scripts/check_org_licenses.py` audits
  the license files, package metadata, pointers, dependency automation and
  settings of every repository against
  [`scripts/org_matrix.json`](scripts/org_matrix.json): `--github` through the
  GitHub API, `--local` over local clones, `--self` for this repository's CI.
  Each repository can call the reusable
  [`.github/workflows/license-check.yml`](.github/workflows/license-check.yml)
  (`templates/ci/license.yml` is the caller template).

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

State at 2027-01-01:

- **Own `CONTRIBUTING.md`:** `selagraph-rs`, `selagraph-ruby`,
  `selagraph-models` and `.github`. `selagraph-rs` still names the Rust Code
  of Conduct; it must point at the org-wide
  [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). The other repositories inherit the
  org-wide guide.
- **Own `SECURITY.md`:** `selagraph-rs` (engine security model) and `.github`
  (this policy, inherited by the other repositories). All public repositories
  have GitHub private vulnerability reporting enabled; see
  [ORG_SETTINGS.md](ORG_SETTINGS.md).
- **`CODE_OF_CONDUCT.md`:** org-wide default inherited by every repository
  that does not carry its own; no repository carries its own today.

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
  checks; the required checks per repository and the current state are in
  [ORG_SETTINGS.md](ORG_SETTINGS.md).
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
| `tree-sitter-selagraph` | `ci.yml`, `release.yml` | crates.io and npm trusted publishing on a version tag (owner-pushed); verifies the tag, grammars and package first |
| `vscode-selagraph` | `ci.yml`, `release.yml` | VS Code Marketplace and Open VSX trusted publishing on a version tag; packages the `.vsix`, verifies and smoke-tests it first |
| `docs` | `generate.yml`, `artifacts.yml`, `samples.yml` | Metanorma site built and deployed to GitHub Pages; artifacts/guides and sample corpus checks on pull requests |
| `selagraph.github.io` | `build_deploy.yml` | Astro site built and deployed to GitHub Pages; triggered by push, pull request, dispatch and the `selagraph-rs-update` repository dispatch |
| `selagraph-models` | `ci.yml`, `tag.yml` | registry gate on pull requests; `registry-v*` tags verified by the owner-pushed tag workflow |
| `selagraph` | none | — |
| `.github` | `governance.yml`, `license-check.yml` (reusable) | no publish: self-checks on pull requests, weekly advisory organization audit, reusable per-repository license check |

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
  acceptable alternative where Renovate is not enabled. Ready-to-copy
  templates for each ecosystem are in
  [`templates/renovate/`](templates/renovate/README.md) and
  [`templates/dependabot/`](templates/dependabot/README.md); the templates
  cover `cargo`, `pip`/`pyproject`, `bundler`, `npm` and `github-actions`.
- **Cover the repository's ecosystems:** `cargo`, `pip`/`pyproject`,
  `bundler`, `npm`, and `github-actions` (workflow action versions). A
  repository with no third-party package dependencies still tracks its
  GitHub Actions versions and toolchain pins. The per-repository ecosystems
  are recorded in [`scripts/org_matrix.json`](scripts/org_matrix.json).
- **Security settings — enabled on all 12 public repositories (2027-01-01,
  selagraph/.github#3):** GitHub private vulnerability reporting, Dependabot
  alerts, Dependabot security updates, and secret scanning with push
  protection. The API evidence and the audit/apply script (`org_settings.py`)
  are in [ORG_SETTINGS.md](ORG_SETTINGS.md).
- **Branch protection** on `main`: require the `cla/ribose` check, a pull
  request review, and the repository's CI checks; disallow force pushes and
  deletions. The desired checks per repository are in
  `scripts/org_matrix.json`; the current state and the owner action to apply
  them are in [ORG_SETTINGS.md](ORG_SETTINGS.md).

## Checklist for a new repository

- [ ] `LICENSE` per the license matrix (MIT for code; CC-BY-4.0 content and
      MIT code for specification/content repositories, with `LICENSE-MIT` and
      `NOTICE`) and the license field in every package manifest.
- [ ] `README` stating what the repository is and where it is published.
- [ ] `CONTRIBUTING.md` if the repository's setup or gates differ from the
      org-wide flow.
- [ ] `SECURITY.md` pointing to [SECURITY.md](SECURITY.md), or its own policy.
- [ ] `ci.yml` running the repository's gates (format, lint, tests, docs,
      typos).
- [ ] `release.yml` if the repository publishes packages, using trusted
      publishing.
- [ ] `renovate.json` (or `.github/dependabot.yml`) from `templates/` covering
      its ecosystems and GitHub Actions.
- [ ] Reusable license check (`templates/ci/license.yml` calling
      `.github/workflows/license-check.yml`).
- [ ] Branch protection on `main` (`cla/ribose`, review, required checks:
      `scripts/org_settings.py --apply --only branch-protection`).
- [ ] Private vulnerability reporting, Dependabot alerts and security updates,
      and secret scanning with push protection enabled
      (`scripts/org_settings.py --apply --only security`).
- [ ] Conventional commits, no AI attribution, no fabricated commit
      identities.

## Per-repository follow-up tracker

State at 2027-01-01. Update this table as items are completed. Every
follow-up is made by a pull request to the repository concerned. "Security
settings — all enabled" means GitHub private vulnerability reporting,
Dependabot alerts, Dependabot security updates, and secret scanning with push
protection are all enabled; the API evidence is in
[ORG_SETTINGS.md](ORG_SETTINGS.md).

| Repository | LICENSE / metadata | Own CONTRIBUTING | Own SECURITY | Dependency automation | Branch protection | Security settings | CI |
|---|---|---|---|---|---|---|---|
| [`selagraph-rs`](https://github.com/selagraph/selagraph-rs) | MIT; Cargo `license = "MIT"` | yes (names the Rust Code of Conduct — follow-up) | yes | `renovate.json` (Ribose preset via parsanol) | no | all enabled | yes |
| [`selagraph-py`](https://github.com/selagraph/selagraph-py) | MIT; pyproject `license = { text = "MIT" }` | org default only | org default only | no | no | all enabled | yes |
| [`selagraph-ruby`](https://github.com/selagraph/selagraph-ruby) | MIT; gemspec and native Cargo `license = "MIT"` | yes | org default only | no | no | all enabled | yes |
| [`selagraph-ts`](https://github.com/selagraph/selagraph-ts) | MIT; package.json `"license": "MIT"` | org default only | org default only | no | no | all enabled | yes |
| [`selagraph-models`](https://github.com/selagraph/selagraph-models) | MIT; no package manifest | yes | org default only | no | no | all enabled | yes (`ci.yml`, `tag.yml`) |
| [`testsuite`](https://github.com/selagraph/testsuite) | no `LICENSE` (CC-BY-4.0 pending; template ready) | org default only | org default only | no | no | all enabled | yes |
| [`tree-sitter-selagraph`](https://github.com/selagraph/tree-sitter-selagraph) | MIT (Selagraph maintainers); package.json and Cargo.toml `MIT` | org default only | org default only | no | no | all enabled | yes (+ `release.yml`) |
| [`vscode-selagraph`](https://github.com/selagraph/vscode-selagraph) | MIT (Selagraph maintainers); package.json `"license": "MIT"` | org default only | org default only | no | no | all enabled | yes (+ `release.yml`) |
| [`docs`](https://github.com/selagraph/docs) | CC-BY-4.0 content + MIT code; `LICENSE`, `LICENSE-MIT`, `NOTICE` | org default only | org default only | no | no | all enabled | yes (`generate`, `artifacts`, `samples`) |
| [`selagraph.github.io`](https://github.com/selagraph/selagraph.github.io) | no `LICENSE` (CC-BY-4.0 content + MIT code pending; template ready); package.json has no `"license"` | org default only | org default only | no | yes (`cla/ribose`) | all enabled | yes (`build_deploy`) |
| [`selagraph`](https://github.com/selagraph/selagraph) | no `LICENSE` (CC-BY-4.0 content + MIT code pending; template ready) | org default only | org default only | no | yes (`cla/ribose`) | all enabled | no workflow |
| [`.github`](https://github.com/selagraph/.github) | CC-BY-4.0 content + MIT code; `LICENSE`, `LICENSE-MIT`, `NOTICE` (this change) | yes | yes | `.github/dependabot.yml` (`github-actions`) (this change) | yes (`cla/ribose`) | all enabled | `governance.yml`, reusable `license-check.yml` (this change) |

The prepared files and the exact copy-paste steps for the repositories that
still lack their license files, pointers or automation are in
[`templates/`](templates/README.md).

### Cross-cutting follow-ups

- [x] Enable GitHub private vulnerability reporting on all public repositories
      — done 2027-01-01 (12 repositories; evidence in
      [ORG_SETTINGS.md](ORG_SETTINGS.md)).
- [x] Enable Dependabot alerts, Dependabot security updates and secret
      scanning (with push protection) on all public repositories — done
      2027-01-01 (12 repositories; evidence in
      [ORG_SETTINGS.md](ORG_SETTINGS.md)).
- [ ] Add branch protection to the repositories without it:
      `selagraph-rs`, `selagraph-py`, `selagraph-ruby`, `selagraph-ts`,
      `selagraph-models`, `testsuite`, `tree-sitter-selagraph`,
      `vscode-selagraph`, `docs` — require `cla/ribose`, a PR review and the
      repository's CI checks. The script (`scripts/org_settings.py --apply
      --only branch-protection`) and the desired checks per repository
      (`scripts/org_matrix.json`) are ready; the owner confirms the required
      review and the check names first ([ORG_SETTINGS.md](ORG_SETTINGS.md)).
- [ ] Update branch protection on `selagraph.github.io` (add the `build`
      check), `selagraph` (add a review) and `.github` (add the
      `Governance checks` check and a review) — owner action after this
      change merges.
- [x] Add `LICENSE` to `docs` — `LICENSE`, `LICENSE-MIT`, `NOTICE`
      (CC-BY-4.0 content + MIT code) are present.
- [x] Add `LICENSE` to `.github` — `LICENSE`, `LICENSE-MIT`, `NOTICE` added
      in selagraph/.github#3; the owner confirms the license and copyright
      holder.
- [ ] Add `LICENSE` to `testsuite` — `LICENSE` (CC BY 4.0) and `NOTICE` from
      `templates/license/testsuite/NOTICE`.
- [ ] Add `LICENSE` to `selagraph` and `selagraph.github.io` — `LICENSE`,
      `LICENSE-MIT`, `NOTICE` from `templates/license/<repo>/NOTICE`, and
      `"license": "MIT"` in the site's `package.json`.
- [ ] Decide the SPDX-header convention (`SPDX-License-Identifier: MIT`) for
      the code repositories and apply it across source files (`docs` and
      `.github` use SPDX headers today; no code repository does).
- [ ] Optionally create a `selagraph/renovate-config` organization preset
      extending `github>riboseinc/renovate-config` (the `parsanol` preset that
      `selagraph-rs` uses lives in another organization); the per-ecosystem
      templates live in `templates/renovate/` until then.
- [x] Add the organization license gate and templates:
      `scripts/check_org_licenses.py`, `scripts/check_repo_license.py`,
      `scripts/validate_templates.py`,
      `.github/workflows/license-check.yml`, `templates/`.
- [ ] Set the `SELAGRAPH_AUDIT_TOKEN` repository secret so the scheduled
      `governance` workflow runs the advisory organization audit
      ([ORG_SETTINGS.md](ORG_SETTINGS.md)).

### Dependency automation follow-ups

The templates are in [`templates/renovate/`](templates/renovate/README.md) and
[`templates/dependabot/`](templates/dependabot/README.md); the per-repository
mapping is in those READMEs.

- [ ] `selagraph-py`: `pip` (`pyproject.toml`, `setup.py`) and
      `github-actions` — `templates/renovate/python.json`, or Dependabot with
      the `pip` and `github-actions` entries.
- [ ] `selagraph-ruby`: `bundler` (`Gemfile`, gemspec), `cargo`
      (`ext/selagraph_native/Cargo.toml`) and `github-actions` — base
      `templates/renovate/renovate.json`, or Dependabot with `directory:
      "/ext/selagraph_native"` for cargo.
- [ ] `selagraph-ts`: `npm` and `github-actions` (the package has no
      third-party dependencies today) — `templates/renovate/npm.json`.
- [ ] `tree-sitter-selagraph`: `npm`, `cargo` and `github-actions` — base
      `templates/renovate/renovate.json` or the combined Dependabot template.
- [ ] `vscode-selagraph`: `npm` and `github-actions` —
      `templates/renovate/npm.json`.
- [ ] `docs`: `bundler` (`Gemfile`: `metanorma-cli`, `metanorma-ribose`),
      `pip` (`tools/requirements.txt`) and `github-actions` — base Renovate
      config or Dependabot with `directory: "/tools"` for pip.
- [ ] `selagraph.github.io`: `npm` and `github-actions` —
      `templates/renovate/npm.json`.
- [ ] `testsuite`: add a requirements file for the validator
      (`pyyaml`, `jsonschema`) and automate `pip` and `github-actions` —
      `templates/renovate/python.json`.
- [ ] `selagraph-models`: `ci.yml` and `tag.yml` now exist; add the
      requirements file for the Python test tooling (`pyyaml`) and automate
      `pip` and `github-actions` — `templates/renovate/python.json`.
- [ ] `selagraph`: no dependencies or workflows yet; no dependency automation
      needed until one is added.
- [x] `.github`: `.github/dependabot.yml` tracks the `github-actions`
      ecosystem (this change).

### Repository guide and policy follow-ups

- [ ] `selagraph-rs`: point the Code of Conduct reference in
      `CONTRIBUTING.md` at the org-wide
      [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) (it still names the Rust Code
      of Conduct).
- [ ] `selagraph-py` and `selagraph-ts`: add a short `CONTRIBUTING.md`
      (build, test and release gates) and a `SECURITY.md` pointer to the org
      policy (the org defaults already apply).
- [x] `selagraph-ruby`: its own `CONTRIBUTING.md` is present (build, test and
      release gates); add a `SECURITY.md` pointer.
- [x] `selagraph-models`: its own `CONTRIBUTING.md` is present (registry
      layout, checksum verification, fixture rules); add a `SECURITY.md`
      pointer.
- [ ] `testsuite`: add a `CONTRIBUTING.md` (case format, schema, validation)
      and a `SECURITY.md` pointer.
- [ ] `tree-sitter-selagraph` and `vscode-selagraph`: add a `CONTRIBUTING.md`
      and a `SECURITY.md` pointer; the release workflows (`release.yml`) now
      publish through trusted publishing.
- [ ] `docs`: add a `CONTRIBUTING.md` (Metanorma build, the specification
      change process, edition and archive rules) and a `SECURITY.md` pointer.
- [ ] `selagraph.github.io`: add a `CONTRIBUTING.md` and a `SECURITY.md`
      pointer; add the site's `build` check to the required status checks.
- [ ] `selagraph`: add a `CONTRIBUTING.md` for the reference corpus
      (`rice.sel`, `sample.sel`) and a `SECURITY.md` pointer.
- [x] `.github`: `LICENSE`, `LICENSE-MIT` and `NOTICE` added with this
      change.
