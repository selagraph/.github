# Organization repository settings

Branch protection, private vulnerability reporting, Dependabot alerts and
security updates, and secret scanning (with push protection) for every public
repository in the [selagraph](https://github.com/selagraph) organization.

The owner holds the administrative authority over repository settings
([GOVERNANCE.md](GOVERNANCE.md)). The scripts in `scripts/` make the settings
auditable and repeatable; the state below was verified on 2027-01-01 through
the GitHub API.

## Desired state

For every public repository in the organization:

| Setting | Desired |
|---|---|
| Private vulnerability reporting | enabled |
| Dependabot alerts (vulnerability alerts) | enabled |
| Dependabot security updates | enabled |
| Secret scanning | enabled |
| Secret scanning push protection | enabled |
| Branch protection on `main` | required status checks: `cla/ribose` and the repository's CI checks; one approving review; force pushes and deletions disallowed |

The machine-readable source of truth per repository is
[`scripts/org_matrix.json`](scripts/org_matrix.json); the settings are audited
by `scripts/check_org_licenses.py --github` and `scripts/org_settings.py`.

## Auditing and applying

```sh
# read-only audit of the licenses, pointers, dependency automation,
# branch protection and security settings
python3 scripts/check_org_licenses.py --github --strict
python3 scripts/org_settings.py --check          # exit 1 when something is missing

# apply: additive only — enables missing settings, never disables
python3 scripts/org_settings.py --apply --only security
python3 scripts/org_settings.py --apply --only branch-protection --repo <name>
```

- A plain invocation of `org_settings.py` reports only; `--apply` is required
  to change anything.
- The apply path never disables a setting and never removes an existing
  required status check: the desired checks are added to the existing ones.
- `gh` must be authenticated as an organization owner, or with a token that
  has admin permission on the repositories.
- In CI the scheduled `governance` workflow's `org-audit` job runs both
  audits in advisory mode with the `SELAGRAPH_AUDIT_TOKEN` repository secret.
  When the secret is not set, the job skips the organization audit.

## State at 2027-01-01

### Security settings — enabled on all 12 public repositories

Enabled by this change (selagraph/.github#3) and verified with
`python3 scripts/org_settings.py --check --only security`
(`0 drift item(s), 0 failure(s)`):

| Repository | Private vulnerability reporting | Dependabot alerts | Dependabot security updates | Secret scanning | Push protection |
|---|---|---|---|---|---|
| `selagraph-rs` | enabled | enabled | enabled | enabled | enabled |
| `selagraph-py` | enabled | enabled | enabled | enabled | enabled |
| `selagraph-ruby` | enabled | enabled | enabled | enabled | enabled |
| `selagraph-ts` | enabled | enabled | enabled | enabled | enabled |
| `selagraph-models` | enabled | enabled | enabled | enabled | enabled |
| `testsuite` | enabled | enabled | enabled | enabled | enabled |
| `tree-sitter-selagraph` | enabled | enabled | enabled | enabled | enabled |
| `vscode-selagraph` | enabled | enabled | enabled | enabled | enabled |
| `docs` | enabled | enabled | enabled | enabled | enabled |
| `selagraph.github.io` | enabled | enabled | enabled | enabled | enabled |
| `selagraph` | enabled | enabled | enabled | enabled | enabled |
| `.github` | enabled | enabled | enabled | enabled | enabled |

The GitHub API evidence for each repository:

- `GET /repos/selagraph/<repo>/private-vulnerability-reporting` →
  `{"enabled": true}`;
- `GET /repos/selagraph/<repo>/vulnerability-alerts` → `204 No Content`;
- `GET /repos/selagraph/<repo>/automated-security-fixes` →
  `{"enabled": true}`;
- `GET /repos/selagraph/<repo>` → `security_and_analysis`:
  `secret_scanning.status = "enabled"`,
  `secret_scanning_push_protection.status = "enabled"`,
  `dependabot_security_updates.status = "enabled"`.

### Branch protection — owner confirmation needed

Current state (`scripts/org_settings.py --check --only branch-protection`):

| Repository | Protected on `main` | Required checks | Required reviews |
|---|---|---|---|
| `selagraph.github.io` | yes | `cla/ribose` | 0 |
| `selagraph` | yes | `cla/ribose` | 0 |
| `.github` | yes | `cla/ribose` | 0 |
| `selagraph-rs`, `selagraph-py`, `selagraph-ruby`, `selagraph-ts`, `selagraph-models`, `testsuite`, `tree-sitter-selagraph`, `vscode-selagraph`, `docs` | no | — | — |

Desired required checks (from `scripts/org_matrix.json`):

| Repository | Required checks |
|---|---|
| `selagraph-rs` | `cla/ribose`, `Spell Check`, `Pre-flight Checks`, `Security Audit`, `Format and Lint`, `Check Unused Dependencies`, `Publish Check`, `Conformance Suite Gate`, `C ABI Smoke` |
| `selagraph-py` | `cla/ribose`, `test` |
| `selagraph-ruby` | `cla/ribose`, `test` |
| `selagraph-ts` | `cla/ribose`, `test` |
| `selagraph-models` | `cla/ribose`, `Spell Check`, `Validate the registry` |
| `testsuite` | `cla/ribose`, `Spell Check`, `Validate the suite`, `Clause crosswalk against the docs sources` |
| `tree-sitter-selagraph` | `cla/ribose`, `test`, `rust` |
| `vscode-selagraph` | `cla/ribose`, `test`, `Smoke test against the published engine release` |
| `docs` | `cla/ribose`, `build`, `Specification artifacts and guides`, `Sample corpus commands` |
| `selagraph.github.io` | `cla/ribose`, `build` |
| `selagraph` | `cla/ribose` |
| `.github` | `cla/ribose`, `Governance checks` |

Branch protection is **not** applied by this change: it changes who may merge
and needs the owner's confirmation on two points — the required pull-request
review (on a repository with one maintainer the author cannot approve their
own pull request) and the required check names (a required check whose
workflow does not run on pull requests blocks merging). After the owner
confirms, apply per repository:

```sh
python3 scripts/org_settings.py --apply --only branch-protection --repo <name>
```

`Governance checks` (`.github`) and `build` (`selagraph.github.io`) exist once
their workflows run on pull requests; `.github` gets `Governance checks` with
this change.

### Private repository

`selagraph/infrastructure` is private and outside the public-repository
matrix; the owner decides its settings separately.

## Checklist

- [x] Private vulnerability reporting enabled on every public repository.
- [x] Dependabot alerts enabled on every public repository.
- [x] Dependabot security updates enabled on every public repository.
- [x] Secret scanning enabled on every public repository.
- [x] Secret scanning push protection enabled on every public repository.
- [ ] Branch protection on `main` with the repository's required checks and a
      required review (owner confirmation; `scripts/org_settings.py --apply
      --only branch-protection`).
- [ ] `SELAGRAPH_AUDIT_TOKEN` repository secret set for the scheduled
      organization audit.
