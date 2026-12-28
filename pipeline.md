# Pipeline

The workflow runs Python quality/API tests, Node syntax/API/contract tests,
secret detection, CodeQL, Semgrep, workflow security, Python and npm
dependency security, SonarQube, Playwright UI, container/SBOM scanning, and
Checkov. A manual workflow dispatch can run OWASP ZAP only when an authorized
staging target is supplied.

## Required repository configuration

- Protected `main` branch and required status checks.
- Protected `staging` environment.
- `SONAR_HOST_URL` and `SONAR_TOKEN`.
- Optional `GITLEAKS_LICENSE`.
- Explicit authorization for every DAST target.
- Required status checks for every mandatory job.

## Failure policy

Missing reports, failed mandatory scans, and failed quality gates block the
pipeline. Findings are baseline-managed and new critical/high regressions
block by default.

## Measurable gates

- Ruff, formatting, MyPy, and Python API/security tests must pass.
- JavaScript syntax checks, API tests, and contract tests must pass.
- `npm audit --audit-level=high` and `pip-audit` must pass.
- Dependabot pull requests for npm and Python dependencies must pass the
  same mandatory CI gates.
- CodeQL and Semgrep must execute for Python and JavaScript.
- SonarQube's configured quality gate must pass.
- Trivy must report no critical/high filesystem or image findings.
- Playwright UI evidence must be uploaded after the ten critical journeys run.

