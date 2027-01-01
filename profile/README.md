# Selagraph

**Selagraph is a model graph authoring language.** A Selagraph document is a
programmable model graph: the text model, the LutaML (LML) models that type it
and the models it imports — Relaton, glossarist, pubid, edoxen, CHAM — are
nodes of one graph, joined by containment, slot, reference and relation
edges. Documents type their sections and blocks by namespaced type values,
evaluate over their own graph (pure, no mode switching) and check themselves
by assertion; every output is a projection and flattening of the same graph.

- **Website:** [www.selagraph.org](https://www.selagraph.org)
- **Specifications (edition 5, syntax v2):** [www.selagraph.org/docs](https://www.selagraph.org/docs/)
- **Design statement:** [selagraph/selagraph](https://github.com/selagraph/selagraph)

## Repositories

| Repository | What it is |
|---|---|
| [selagraph-rs](https://github.com/selagraph/selagraph-rs) | The reference implementation: the `selagraph` engine crate (parser, LML import, evaluator, projections), `selagraph-ffi` (the C ABI every runtime binds), `selagraph-cli`, wasm builds and the language server |
| [selagraph-py](https://github.com/selagraph/selagraph-py) | Python runtime — the engine through the C ABI |
| [selagraph-ruby](https://github.com/selagraph/selagraph-ruby) | Ruby runtime — the engine through the C ABI (magnus) |
| [selagraph-ts](https://github.com/selagraph/selagraph-ts) | TypeScript runtime — the engine through its wasm build |
| [selagraph-models](https://github.com/selagraph/selagraph-models) | Standard model library (LML): `iso-standard`, `relaton`, `glossarist`, `pubid`, `units` (the `unitsml` family), `edoxen`, `cham` |
| [testsuite](https://github.com/selagraph/testsuite) | The conformance suite (R8) every runtime runs |
| [tree-sitter-selagraph](https://github.com/selagraph/tree-sitter-selagraph) | Tree-sitter grammar for syntax v2 |
| [vscode-selagraph](https://github.com/selagraph/vscode-selagraph) | VS Code extension and language client |
| [docs](https://github.com/selagraph/docs) | The Core and Extension specification series and the samples |
| [selagraph.github.io](https://github.com/selagraph/selagraph.github.io) | The website |
| [.github](https://github.com/selagraph/.github) | Organization-wide community health files |

## Contributing, governance and security

- [CONTRIBUTING.md](https://github.com/selagraph/.github/blob/main/CONTRIBUTING.md)
  — the contribution flow, the Ribose CLA (required before a pull request can
  merge), conventional commits and licensing.
- [GOVERNANCE.md](https://github.com/selagraph/.github/blob/main/GOVERNANCE.md)
  — roles, decision-making, the specification change (RFC) process and the
  owner's release and version decisions.
- [CODE_OF_CONDUCT.md](https://github.com/selagraph/.github/blob/main/CODE_OF_CONDUCT.md),
  [SUPPORT.md](https://github.com/selagraph/.github/blob/main/SUPPORT.md) and
  [SECURITY.md](https://github.com/selagraph/.github/blob/main/SECURITY.md)
  — report a vulnerability privately to <security@ribose.com>.
- [REPO_STANDARDS.md](https://github.com/selagraph/.github/blob/main/REPO_STANDARDS.md)
  — repository standards and the per-repository follow-up tracker.

Selagraph is an open-source project of Ribose Inc.
