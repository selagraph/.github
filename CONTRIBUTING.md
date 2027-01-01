# Contributing to Selagraph

Thank you for contributing to a Selagraph project.

By participating you agree to follow the
[Code of Conduct](CODE_OF_CONDUCT.md).

## Where to report

- A **bug**: open an issue on the repository concerned with the **Bug
  report** template.
- A **feature request**: open an issue with the **Feature request** template.
- A **specification change**: open a Specification change (RFC) issue on
  [selagraph/docs](https://github.com/selagraph/docs); the process is in
  [GOVERNANCE.md](GOVERNANCE.md).
- A **security vulnerability**: do not open a public issue; follow
  [SECURITY.md](SECURITY.md).
- A **conduct problem**: follow [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
- Help with anything else: see [SUPPORT.md](SUPPORT.md).

## Repository guides

Every repository inherits this guide and the [Code of Conduct](CODE_OF_CONDUCT.md),
[SECURITY.md](SECURITY.md) and [SUPPORT.md](SUPPORT.md) through the
organization's community health defaults. Repositories whose setup or gates
differ carry their own `CONTRIBUTING.md`:

- [selagraph-rs](https://github.com/selagraph/selagraph-rs/blob/main/CONTRIBUTING.md)
  — the Rust engine, C ABI, CLI, wasm builds and language server. Its guide
  names the Rust Code of Conduct; the organization's
  [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) applies to every repository
  alongside it.
- [selagraph-ruby](https://github.com/selagraph/selagraph-ruby/blob/main/CONTRIBUTING.md)
  — the Ruby runtime and its native extension.
- [selagraph-models](https://github.com/selagraph/selagraph-models/blob/main/CONTRIBUTING.md)
  — the standard model library registry.

A repository's own `CONTRIBUTING.md` takes precedence for that repository but
must not weaken the Ribose CLA, the [Code of Conduct](CODE_OF_CONDUCT.md) or
the security-reporting channel in [SECURITY.md](SECURITY.md). The
per-repository status and the remaining guides are tracked in
[REPO_STANDARDS.md](REPO_STANDARDS.md).

## Ribose Contributor License Agreement

Before your first pull request can be merged in any Ribose GitHub
organization, you need to be covered by the Ribose Contributor License
Agreement (CLA). Sign once; one signature covers every Ribose
organization.

- **Individual contributors** — sign the Individual CLA at
  <https://cla.ribose.com/icla>. The `cla/ribose` check on your pull
  request reports the state. You can also sign from the pull request by
  commenting `@ribose-cla agree` and completing the one-click link the
  App replies with.
- **Corporate contributors** — if your employer has an executed
  Organization CLA, the employer's Point of Contact adds your GitHub
  handle to its Schedule A at <https://cla.ribose.com/organizations>, or
  you can request coverage there yourself. No individual signature is
  then needed.
- **The full guide** — the signing flows (including the automatic Ribose
  ID account created from GitHub) and the agreement text are at
  <https://github.com/riboseinc/cla/blob/main/docs/SIGNING.md>.

Where branch protection requires `cla/ribose`, an unsigned pull request
cannot merge. The check re-evaluates on the next push; a maintainer can
re-run it if it lags.

## Contributing a change

1. **Branch.** Fork the repository (or, with write access, create a branch);
   never commit to `main`. One focused change per pull request.
2. **Discuss first.** For a behaviour change, the specification moves first:
   an accepted specification change in
   [selagraph/docs](https://github.com/selagraph/docs)
   ([GOVERNANCE.md](GOVERNANCE.md)), and where the change is testable a
   conformance case in [selagraph/testsuite](https://github.com/selagraph/testsuite).
   A runtime does not re-implement a rule of the language: the engine is
   implemented once in `selagraph-rs` and every runtime binds it.
3. **Tests and gates.** Add tests for the change and make the repository's CI
   gates pass (`ci.yml`). The repository's own `CONTRIBUTING.md` or `README`
   lists its setup and gates — for example
   [selagraph-rs CONTRIBUTING.md](https://github.com/selagraph/selagraph-rs/blob/main/CONTRIBUTING.md).
   The pull request template carries the checklist.
4. **Pull request.** Open the pull request and fill in the template; link
   the issue or specification clause it addresses. A pull request merges
   after maintainer approval and with its required checks green (`cla/ribose`
   where branch protection requires it). In repositories with the
   `auto-merge` workflow, a pull request labelled `auto-merge` merges itself
   once approved and green.
5. **Do not release.** The version number and releases are the owner's
   decision and go through the release workflows ([GOVERNANCE.md](GOVERNANCE.md));
   do not push tags, publish packages or edit version files by hand.

## Commit messages

Use [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <subject>
```

`feat`, `fix`, `docs`, `refactor`, `test`, `chore`, `perf`, `ci`. A breaking
change is `feat!:` or `fix!:`.

**No AI attribution.** Commit messages, pull requests, issues, code and
documentation carry no AI or tool attribution: no `Co-authored-by:` trailer
for an AI or automation tool, no "Generated with ..." or "AI-assisted" footer,
and no attribution emoji. A commit's author is a real person — or, for
automation, the repository's real automation identity, never a made-up name
or email address. Automation commits stay off feature-branch pull request
history.

## Licensing

Contributions are accepted under the license of the repository they target.
The code repositories are MIT licensed (SPDX: `MIT`); the specification and
content repositories are CC BY 4.0 (SPDX: `CC-BY-4.0`) for their content and
MIT for their code, and `testsuite` is CC BY 4.0. The `LICENSE` file of each
repository is authoritative (some code repositories name Ribose Inc. and some
the Selagraph maintainers), and [NOTICE](NOTICE) records the license matrix
of the organization. By contributing you confirm that you have the right to
submit the work, that it is covered by the Ribose CLA, and that you agree it
is provided under the repository's license. Do not change a repository's
license or copyright notice without the owner's approval.

## Development conventions

The estate's development guidelines live in
<https://github.com/riboseinc/oss-guides>. A repository that carries its
own contributor guide or README takes precedence for that repository.

The organization's repository standards and the per-repository follow-up
tracker are in [REPO_STANDARDS.md](REPO_STANDARDS.md).
