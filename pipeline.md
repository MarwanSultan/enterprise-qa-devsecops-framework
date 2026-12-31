# CI Pipeline

The GitHub Actions workflow runs for pushes and pull requests targeting
`main`. It contains two parallel jobs: Python quality/tests and Playwright.
Both jobs fail the workflow when a required check fails.

## Stages

1. **Checkout and setup** — create an isolated Python environment, install
   Python/Node dependencies, and install required Playwright browsers.
2. **Quality checks** — run Ruff, MyPy, and JavaScript syntax checks.
3. **Automated tests** — run the full Python suite and all headless
   Playwright API, contract, route, and UI tests.
4. **Dependency audits** — run `pip-audit` in an isolated Python environment
   and `npm audit`.
5. **Reporting** — optionally publish test results to ReportPortal and upload
   the Playwright HTML report on GitHub Actions.

The API/contract tests use the loopback mock server. Production UI checks are
read-only.

## Deliberately excluded

Hosted CI does not run Gitleaks, SAST, SonarQube, container/SBOM, IaC, DAST, or
load-test jobs. Gitleaks remains enabled in the local staged-file pre-commit
hook. ReportPortal requires the `REPORTPORTAL_API_KEY` secret and
`REPORTPORTAL_ENDPOINT` and `REPORTPORTAL_PROJECT` repository variables.

## Required status checks

Require the `Python quality and tests` and `Playwright tests` jobs for merges
to `main`. Other removed scan jobs should not remain as required checks in
branch protection.
