# Security

## Controls

- Read-only production test scope.
- Pydantic configuration and model validation.
- Gitleaks scans staged changes in the local pre-commit hook.
- `pip-audit` and `npm audit` run in hosted CI.
- Dependabot-managed weekly npm and Python dependency updates.
- Least-privilege workflow permissions.
- Optional ReportPortal credentials are supplied through GitHub secrets and
  variables.
- Loopback-only mock API for API and contract testing.

SAST, container/IaC scans, DAST, and load tests are not part of the basic CI
workflow.

## Compliance boundary

Tool integration does not claim FedRAMP authorization, FISMA compliance, ATO,
or formal NIST compliance. Formal compliance and penetration testing require
authorized assessors.

