# selagraph/.github

Organization-level community health files for the
[selagraph](https://github.com/selagraph) GitHub organization. GitHub applies
these defaults to any repository in the organization that does not carry its
own file of that type; a repository's own file takes precedence for that
repository.

| File | Purpose |
|---|---|
| [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) | Contributor Covenant 2.1, org-wide |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Contribution flow, the Ribose CLA, conventional commits, no AI attribution, licensing |
| [`GOVERNANCE.md`](GOVERNANCE.md) | Roles, decision process, specification change (RFC) control, release and version decisions |
| [`SECURITY.md`](SECURITY.md) | Vulnerability reporting, the advisory process, scope across repositories |
| [`SUPPORT.md`](SUPPORT.md) | Support channels, support SLA, supported versions, release cadence |
| [`REPO_STANDARDS.md`](REPO_STANDARDS.md) | Repository standards (license/SPDX, CONTRIBUTING/SECURITY pointers, dependency automation) and the per-repository follow-up tracker |
| [`ORG_SETTINGS.md`](ORG_SETTINGS.md) | Branch-protection and security-settings checklist, the audit/apply scripts, and the current state |
| [`LICENSE`](LICENSE) | CC BY 4.0, the license of the content (community health and governance documents, NOTICE templates) |
| [`LICENSE-MIT`](LICENSE-MIT) | MIT, the license of the code (scripts, workflows, Renovate/Dependabot/CI templates) |
| [`NOTICE`](NOTICE) | License and attribution notice: the dual licensing of this repository and the license matrix of the Selagraph repositories |
| [`scripts/`](scripts) | Organization audit and settings scripts: `check_org_licenses.py`, `check_repo_license.py`, `org_settings.py`, `validate_templates.py`, `org_matrix.json` |
| [`templates/`](templates/README.md) | Ready-to-copy Renovate and Dependabot configs per ecosystem, prepared license NOTICE files, and the reusable license-check workflow caller |
| [`.github/ISSUE_TEMPLATE/`](.github/ISSUE_TEMPLATE) | Bug report, feature request and specification change (RFC) forms, and their configuration |
| [`.github/PULL_REQUEST_TEMPLATE.md`](.github/PULL_REQUEST_TEMPLATE.md) | Pull request checklist |
| [`.github/workflows/`](.github/workflows) | `governance.yml` (self-check on pull requests, weekly advisory org audit) and `license-check.yml` (reusable per-repository license check) |
| [`.github/dependabot.yml`](.github/dependabot.yml) | Dependabot updates for this repository's GitHub Actions versions |
| [`profile/README.md`](profile/README.md) | Organization profile shown at [github.com/selagraph](https://github.com/selagraph) |

`LICENSE` cannot be a default: every repository carries its own license file.
Issue templates are all-or-nothing — a repository that defines its own
`.github/ISSUE_TEMPLATE` replaces these defaults completely.

Changes to these files are made by pull request and approved by the organization
owner (see [GOVERNANCE.md](GOVERNANCE.md)).

## License

This repository is licensed by content type: the community health and
governance documents and the license NOTICE templates are licensed under
Creative Commons Attribution 4.0 International, SPDX
`SPDX-License-Identifier: CC-BY-4.0` ([`LICENSE`](LICENSE)); the scripts, the
workflow code and the Renovate, Dependabot and CI templates are licensed under
the MIT License, SPDX `SPDX-License-Identifier: MIT`
([`LICENSE-MIT`](LICENSE-MIT)). [`NOTICE`](NOTICE) records the attribution and
the license matrix of every Selagraph repository. The `LICENSE` file of each
repository is authoritative for that repository.
