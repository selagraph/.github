# Governance of the Selagraph project

Selagraph is an open-source project of Ribose Inc., developed in the
[selagraph](https://github.com/selagraph) GitHub organization. This document
sets out the roles in the project, how decisions are made, how the
specification changes (the specification RFC process), and how releases and
versions are decided. It applies to every repository in the organization.

## The project

Selagraph is a model graph authoring language. A Selagraph document is a
programmable model graph: the text model, the LutaML (LML) models that type it
and the models it imports are nodes of one graph, joined by containment, slot,
reference and relation edges. Documents evaluate over their own graph, and
every output is a projection and flattening of the same graph.

The repositories are grouped as:

| Group | Repositories |
|---|---|
| Specification | [`docs`](https://github.com/selagraph/docs) (the Core and Extension series), [`selagraph`](https://github.com/selagraph/selagraph) (design statement and reference corpus) |
| Reference implementation | [`selagraph-rs`](https://github.com/selagraph/selagraph-rs) (engine, C ABI, CLI, wasm builds, language server) |
| Models and conformance | [`selagraph-models`](https://github.com/selagraph/selagraph-models), [`testsuite`](https://github.com/selagraph/testsuite) |
| Runtimes and editor tooling | [`selagraph-py`](https://github.com/selagraph/selagraph-py), [`selagraph-ruby`](https://github.com/selagraph/selagraph-ruby), [`selagraph-ts`](https://github.com/selagraph/selagraph-ts), [`tree-sitter-selagraph`](https://github.com/selagraph/tree-sitter-selagraph), [`vscode-selagraph`](https://github.com/selagraph/vscode-selagraph) |
| Website and community health | [`selagraph.github.io`](https://github.com/selagraph/selagraph.github.io), [`.github`](https://github.com/selagraph/.github) |

## Roles

### Owner — Ribose Inc.

Ribose Inc. is the owner of the Selagraph project. The owner holds the
organization's administrative authority and is accountable for:

- the specification series and its editions;
- the repositories, their licenses, settings and branch protection;
- releases and version numbers;
- security disclosure decisions;
- the appointment and removal of maintainers;
- the Contributor License Agreement and contributor records.

The owner designates maintainers to exercise day-to-day authority on its
behalf. The owner decides where this document reserves a decision to the
owner, and whenever maintainers do not reach consensus.

### Maintainers

Maintainers are the people the owner grants write access to the repositories.
Maintainers:

- review, approve and merge pull requests — a pull request merges only after
  approval and with its required checks green;
- triage issues, apply templates and labels, and keep the issue tracker
  useful;
- maintain CI, branch protection, release workflows and dependency
  automation;
- respond to security reports and prepare fixes under
  [SECURITY.md](SECURITY.md);
- prepare and run releases through the repository release workflows, at the
  version the owner decides.

Maintainers are appointed and removed by the owner. A maintainer acts in the
public record of the repository — issues, pull requests, alerts, advisories,
release notes and review comments.

### Contributors

Contributors are everyone who reports an issue, proposes a specification
change or submits a pull request.

- Contributions are made through pull requests; no contributor commits
  directly to `main`.
- Before a pull request can merge, the contributor must be covered by the
  Ribose Contributor License Agreement ([CONTRIBUTING.md](CONTRIBUTING.md)).
- Contributors follow [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) and the
  contribution guide of the repository (`CONTRIBUTING.md` in the repository,
  otherwise the org-wide [CONTRIBUTING.md](CONTRIBUTING.md)).

## Decision process

1. **The specification is normative.** The Core and Extension series in
   [selagraph/docs](https://github.com/selagraph/docs) (edition 5, syntax v2)
   is normative. Where documents differ, Core 0 governs. A behaviour that the
   specification does not state is a specification defect: an issue on
   `selagraph/docs` precedes the implementation.
2. **Consensus among maintainers.** Day-to-day technical decisions are made by
   rough consensus among the maintainers in the issue or pull request where
   the matter is raised, guided by the specification, conformance and
   technical merit.
3. **The owner decides when consensus is not reached.** An unresolved
   disagreement is escalated to the owner, whose decision is recorded with its
   rationale on the issue or pull request. Decisions the rules below reserve
   to the owner are the owner's alone.
4. **Pull requests only.** Every change reaches `main` through a pull request
   that has been approved and whose required checks are green. Repositories
   that enable the `auto-merge` workflow merge a pull request labelled
   `auto-merge` automatically once it is approved and green
   (`selagraph-rs`). No one commits directly to `main`, pushes a tag or
   publishes a release outside the release workflows.
5. **Recorded in public.** A decision is recorded in the issue, pull request
   or specification change that raised it, not in a private channel.
6. **Changing this document.** Changes to this document and the other files in
   `selagraph/.github` are made by pull request and approved by the owner.

## Specification change control (the RFC process)

The normative specification is the edition-5 series in
[selagraph/docs](https://github.com/selagraph/docs): Core 0, Core I, Core II,
Extensions 1–11, the references R1–R8 and the guides G1–G5. The edition-4
sources are preserved under `docs/archive/` and do not govern new work.

A change to the specification is requested and tracked as a **Specification
change (RFC)**:

1. **Request.** Open an issue on
   [selagraph/docs](https://github.com/selagraph/docs/issues/new/choose) with
   the Specification change template (provided org-wide from
   `.github/ISSUE_TEMPLATE/spec_change.yml`). The request states:

   - the problem and its motivation;
   - the affected documents and clauses;
   - the proposed change, with wording or a sample document;
   - the compatibility and edition impact — whether existing valid syntax-v2
     documents, tools or conformance cases change;
   - the conformance cases the change implies (R8).
2. **Discussion and review.** The request is discussed in the issue. The
   maintainers review it against the specification principles and the
   conformance suite; the owner decides whether it is accepted.
3. **Acceptance.** An accepted RFC is approved by the owner after maintainer
   consensus. There is no separate RFC archive: the accepted RFC is the change
   to the specification documents in `selagraph/docs`, together with the issue
   that records the decision.
4. **Specification pull request.** The change is made by a pull request to
   `selagraph/docs` updating every affected document — the Core or Extension
   document and the references it moves (R1–R8, the guides G1–G5 and the
   samples, G4).
5. **Conformance.** Where the change is testable, a case is added or updated
   in [selagraph/testsuite](https://github.com/selagraph/testsuite) (R8) in
   the same or a linked change. The suite is the one every runtime runs.
6. **Implementation follows.** Code follows the accepted specification.
   `selagraph-rs` implements the language once — engine, C ABI, wasm, language
   server; the runtimes bind the engine and do not re-implement a rule. A
   behaviour change the specification does not authorise is rejected or
   redirected to this process.
7. **Editions.** A breaking change to the published syntax is an edition-level
   decision of the owner, with a migration path in the guides (G1). The
   current edition is edition 5 (syntax v2).

## Releases and version decisions

**The version number is the owner's decision.** A maintainer does not choose,
bump or change a version number on their own; a released change goes through
the repository's release workflow, never through a hand-edited version file or
a hand-pushed tag.

- **Engine and CLI (`selagraph-rs`).** Conventional commits merged to `main`
  (see [CONTRIBUTING.md](CONTRIBUTING.md)) drive `release-plz`: release-plz
  prepares a release pull request with the changelog and version; when the
  release is made, the workflow publishes the `selagraph` and `selagraph-cli`
  crates, creates the GitHub release and its tags, and the release-binary and
  wasm-release workflows attach the CLI binaries (Linux, macOS, Windows),
  `selagraph.wasm` and `selagraph-cli.wasm`. The semantic-version convention
  (`feat:` minor, `fix:` patch, `feat!:`/`fix!:` major) records the shape of
  the change; the version actually released is the owner's decision.
- **Runtimes (`selagraph-py`, `selagraph-ruby`, `selagraph-ts`).** A runtime is
  published from a published GitHub release of its repository (or a manual
  dispatch of `release.yml`) through each registry's trusted publishing — PyPI,
  RubyGems and npm, proved through GitHub Actions OIDC; no long-lived publish
  tokens are stored. A runtime is released at the engine release it binds.
- **Specification (`docs`).** The Metanorma site is built and deployed to
  GitHub Pages by the `generate` workflow on pushes to `main`.
- **Website (`selagraph.github.io`).** Built and deployed by `build_deploy.yml`
  on pushes to `main` and on the `selagraph-rs-update` repository dispatch
  sent by the engine's release workflow.
- **Tags and releases.** Created by the release workflows, never pushed by
  hand.
- **Cadence.** No fixed calendar cadence is promised; see
  [SUPPORT.md](SUPPORT.md).
