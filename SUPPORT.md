# Support

Selagraph is an open-source project of Ribose Inc., developed in the
[selagraph](https://github.com/selagraph) GitHub organization. Support is
provided by the maintainers through GitHub. This document lists the support
channels, what to expect (the support SLA), the supported versions and the
release cadence. The governance of the project is in
[GOVERNANCE.md](GOVERNANCE.md).

## Getting help

| To … | Use |
|---|---|
| Read the specification and guides | [www.selagraph.org/docs](https://www.selagraph.org/docs/) — Core 0, Core I, Core II, Extensions 1–11, references R1–R8, guides G1–G5 |
| Report a bug | The Issues tab of the repository concerned, with the **Bug report** template |
| Request a feature | The Issues tab of the repository concerned, with the **Feature request** template |
| Propose a specification change | [selagraph/docs issues](https://github.com/selagraph/docs/issues), with the **Specification change (RFC)** template ([GOVERNANCE.md](GOVERNANCE.md)) |
| Report a security vulnerability | Privately, to <security@ribose.com> as described in [SECURITY.md](SECURITY.md). Never open a public issue for a vulnerability. |
| Report a conduct problem | As described in [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) |
| Contribute a change | [CONTRIBUTING.md](CONTRIBUTING.md) |

Support is provided through GitHub Issues on the repository concerned (or
`selagraph/docs` for the specification). There is no other official support
channel.

Which repository holds which part:

| Part | Repository |
|---|---|
| Engine, C ABI, CLI, wasm builds, language server | [`selagraph/selagraph-rs`](https://github.com/selagraph/selagraph-rs) |
| Python runtime | [`selagraph/selagraph-py`](https://github.com/selagraph/selagraph-py) |
| Ruby runtime | [`selagraph/selagraph-ruby`](https://github.com/selagraph/selagraph-ruby) |
| TypeScript runtime | [`selagraph/selagraph-ts`](https://github.com/selagraph/selagraph-ts) |
| Standard models | [`selagraph/selagraph-models`](https://github.com/selagraph/selagraph-models) |
| Conformance suite | [`selagraph/testsuite`](https://github.com/selagraph/testsuite) |
| Editor tooling (tree-sitter grammar, VS Code extension) | [`selagraph/tree-sitter-selagraph`](https://github.com/selagraph/tree-sitter-selagraph), [`selagraph/vscode-selagraph`](https://github.com/selagraph/vscode-selagraph) |
| Specifications | [`selagraph/docs`](https://github.com/selagraph/docs) |
| Website | [`selagraph/selagraph.github.io`](https://github.com/selagraph/selagraph.github.io) |

## What to include

- The repository, the package version (or commit SHA) and the environment
  (operating system, runtime and version).
- A minimal `.sel` document, input or command that reproduces the problem,
  the actual result and the expected result. For a diagnostic, its code (for
  example `SG-IO-004`) and its output (`selagraph check --format json`).
- For a specification question, the document and clause it concerns.
- For a feature request, the problem it solves and, where relevant, the
  specification clause it would touch.

The issue forms ask for these fields.

## Support SLA

- **Community support is best-effort.** Issues and pull requests are triaged
  by maintainers as time allows; there is no guaranteed response or
  resolution time for general issues.
- **Security reports**: initial response within 48 hours and a status update
  within 7 days, as stated in [SECURITY.md](SECURITY.md).
- **Conduct reports**: reviewed promptly and in confidence, as stated in
  [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
- **Fixes**: a fix is released through the repository's release workflow; an
  issue is closed when the fix is merged or the change is made.

## Supported versions

Selagraph is pre-1.0: the current release line is `0.0.x`. The latest
release of each package is supported; older releases are not maintained.

| Package | Published to |
|---|---|
| `selagraph`, `selagraph-cli` | crates.io |
| `selagraph` (Python runtime) | PyPI |
| `selagraph` (Ruby runtime) | RubyGems |
| `selagraph` (TypeScript runtime) | npm |

The conformance suite, the standard models, the tree-sitter grammar and the
VS Code extension are distributed from their repositories; the latest release
(or `main`) is supported.

Security fixes are made on the latest release line and released through the
release workflow; see [SECURITY.md](SECURITY.md). Before 1.0, a `0.0.x`
release may contain breaking changes; breaking changes are marked in the
changelog and in the commit (`feat!:` or `fix!:`), and a change to the syntax
is made by a new specification edition ([GOVERNANCE.md](GOVERNANCE.md)).

## Release cadence

**There is no fixed calendar cadence.** Selagraph is pre-1.0 and releases are
made when a coherent set of changes is ready, reviewed and green, at the
version the owner decides ([GOVERNANCE.md](GOVERNANCE.md)).

- **Engine and CLI (`selagraph-rs`).** Merged conventional commits on `main`
  are gathered by release-plz into a release pull request. A release publishes
  the `selagraph` and `selagraph-cli` crates to crates.io (trusted
  publishing), creates the GitHub release and its tags, and attaches the CLI
  binaries for Linux, macOS and Windows, the browser `selagraph.wasm` and the
  WASI `selagraph-cli.wasm`.
- **Runtimes (`selagraph-py`, `selagraph-ruby`, `selagraph-ts`).** Each
  runtime is published from a published GitHub release of its repository (or
  a manual dispatch of `release.yml`) through registry trusted publishing
  (PyPI, RubyGems, npm). Runtime releases follow the engine releases they
  bind.
- **Specification (`docs`).** The site is rebuilt and deployed to GitHub
  Pages on every push to `main`.
- **Website (`selagraph.github.io`).** Deployed on every push to `main` and
  on the engine-release repository dispatch.
- **Announcements.** Release notes appear on the repository's GitHub Releases
  and notable releases are announced on [www.selagraph.org](https://www.selagraph.org).
