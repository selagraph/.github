# Security Policy

This is the security policy of the [selagraph](https://github.com/selagraph)
GitHub organization. It applies to every repository in the organization. Where
a repository carries its own `SECURITY.md` — today
[selagraph-rs](https://github.com/selagraph/selagraph-rs/blob/main/SECURITY.md)
— that policy applies to that repository alongside this one. A repository
without its own `SECURITY.md` inherits this file through the organization's
community health defaults.

Every public repository in the organization already has GitHub's private
vulnerability reporting, Dependabot alerts and security updates, and secret
scanning with push protection enabled ([ORG_SETTINGS.md](ORG_SETTINGS.md)).

## Reporting a vulnerability

**Do not** open a public issue, pull request, discussion or comment for a
security vulnerability.

Report it privately to <security@ribose.com>, or — on any public repository
with GitHub private vulnerability reporting enabled — through the
repository's **Security → Report a vulnerability** form. Include:

- the repository, package and version (or commit SHA) affected;
- a description of the vulnerability and its potential impact;
- steps to reproduce, or a proof of concept;
- any suggested fix;
- how you would like to be credited and whether you intend to disclose
  publicly.

We acknowledge a report within 48 hours and give a status within 7 days.

Please test only against your own documents, deployments and installations.
Do not access, modify or exfiltrate data that is not yours, and do not
publicly disclose the vulnerability before a fix is released; we will agree
the disclosure date with you.

## Repositories and scope

The organization's public repositories and the surfaces they present:

| Repository | Surface | Policy |
|---|---|---|
| [`selagraph/selagraph-rs`](https://github.com/selagraph/selagraph-rs) | The `selagraph` engine, `selagraph-ffi` C ABI, `selagraph-cli`, wasm builds, language server, grammar artifact and evaluator | [SECURITY.md](https://github.com/selagraph/selagraph-rs/blob/main/SECURITY.md) (engine security model) and this policy |
| [`selagraph/selagraph-py`](https://github.com/selagraph/selagraph-py) | Python runtime binding the C ABI | this policy |
| [`selagraph/selagraph-ruby`](https://github.com/selagraph/selagraph-ruby) | Ruby runtime and its magnus native extension | this policy |
| [`selagraph/selagraph-ts`](https://github.com/selagraph/selagraph-ts) | TypeScript runtime binding the wasm build | this policy |
| [`selagraph/selagraph-models`](https://github.com/selagraph/selagraph-models) | Standard model library (LML models) | this policy |
| [`selagraph/testsuite`](https://github.com/selagraph/testsuite) | Conformance cases, schemas and the validator | this policy |
| [`selagraph/tree-sitter-selagraph`](https://github.com/selagraph/tree-sitter-selagraph) | Tree-sitter grammar, node and Rust bindings, highlight queries | this policy |
| [`selagraph/vscode-selagraph`](https://github.com/selagraph/vscode-selagraph) | VS Code extension and language client | this policy |
| [`selagraph/docs`](https://github.com/selagraph/docs) | Specification sources, samples and the IANA dossier | this policy |
| [`selagraph/selagraph.github.io`](https://github.com/selagraph/selagraph.github.io) | Website | this policy |
| [`selagraph/selagraph`](https://github.com/selagraph/selagraph) | Design statement and reference corpus | this policy |
| [`selagraph/.github`](https://github.com/selagraph/.github) | Organization health files and defaults | this policy |

### In scope

- Memory-safety defects, panics or soundness bugs in the engine, parser,
  evaluator, projections, C ABI, wasm builds, native extensions or language
  server.
- A crafted document, model or conformance input that escapes a declared
  budget (steps, iterations, depth, output) or violates the evaluation
  properties: pure evaluation, no file, clock or randomness reads during
  evaluation, sealed grammar artifacts and pinned models with checksums
  (Core II; Extension 7).
- A path, permission or include/model resolution problem, or a checksum or
  integrity check that can be bypassed.
- A vulnerability in a runtime binding, in the tree-sitter grammar bindings,
  in the VS Code extension or on the website.
- A supply-chain or release-integrity problem: CI workflow permissions,
  trusted publishing, artifact integrity or secrets exposure.
- Any other vulnerability with a concrete security impact on Selagraph users.

### Out of scope

- Vulnerabilities in third-party dependencies with no exploitable path through
  Selagraph; report those upstream, and tell us if a Selagraph package is
  affected.
- Issues that require an attacker who can already run arbitrary code or modify
  the installed engine or host.
- Denial of service through limits you chose to allow: a document whose
  declared budgets are enforced as specified is the documented design
  (Core II, *Limits*). A budget that is declared but not enforced is in scope.
- Spam, social engineering and reports already fixed in the latest release.

## Repository policies and pointers

| Repository | Own `SECURITY.md` | Note |
|---|---|---|
| [`selagraph/selagraph-rs`](https://github.com/selagraph/selagraph-rs) | yes | engine security model; applies alongside this policy |
| every other repository | inherited | this file applies through the organization defaults |

A repository that adds its own `SECURITY.md` must point to this policy or
state its own; it must not weaken the private reporting channel. The
per-repository follow-ups are tracked in
[REPO_STANDARDS.md](REPO_STANDARDS.md).

## Advisory process

1. **Acknowledge** — within 48 hours; the report is handled confidentially by
   the maintainers and the owner.
2. **Triage** — within 7 days: confirm or dispute the report, assess severity,
   identify the affected repositories and versions, and agree a plan with the
   reporter.
3. **Fix** — the fix is made on a branch, reviewed, merged and released
   through the repository's release workflow, at the version the owner decides
   ([GOVERNANCE.md](GOVERNANCE.md)). Tests and, where applicable, a
   conformance case in `selagraph/testsuite` accompany the fix.
4. **Advisory** — after the patched release, a GitHub Security Advisory
   (GHSA) is published on the affected repository with the description,
   affected versions and fixed versions; a CVE is requested where one is
   warranted.
5. **Credit** — the reporter is credited in the advisory unless they prefer
   otherwise.
6. **Disclosure** — the advisory is published at a date agreed with the
   reporter, once a fix is available.

## Supported versions

| Component | Supported |
|---|---|
| `selagraph`, `selagraph-cli` (crates.io), wasm builds, language server | latest `0.0.x` release |
| `selagraph` Python runtime (PyPI) | latest `0.0.x` release |
| `selagraph` Ruby runtime (RubyGems) | latest `0.0.x` release |
| `selagraph` TypeScript runtime (npm) | latest `0.0.x` release |
| `tree-sitter-selagraph`, `vscode-selagraph` | latest release (or `main`) |

Security fixes are made on the latest release line; older versions are not
supported.

## Security considerations of Selagraph

The engine treats a document as untrusted input. The design is stated in
Core II and Extension 7 and in the
[selagraph-rs security policy](https://github.com/selagraph/selagraph-rs/blob/main/SECURITY.md):

- **Pure evaluation.** Evaluation is a pure function of the document, the
  loaded models, the declared inputs and the options (Core II). The engine
  does no I/O, reads no clock and draws no randomness during evaluation.
- **Budgets and limits.** A document declares the limits on steps, iterations,
  depth and output; an exceeded budget is a diagnostic (Core II, *Limits*).
- **No key reads during evaluation.** A key is an input option, never a file,
  a device or a network read (Extension 7).
- **Sealed artifacts.** The grammar is compiled once into a sealed artifact
  with a checksum; the artifact is loaded, never the grammar source.
- **Pinned models.** A lockfile pins every resolved model by version, location
  and checksum (Extension 1), and a checksum mismatch is a diagnostic.
