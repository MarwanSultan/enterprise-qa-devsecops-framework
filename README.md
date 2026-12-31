# Enterprise QA and DevSecOps Framework

Production-safe Playwright and Pytest framework for public SSA.gov journeys,
controlled API contract tests, accessibility checks, Allure evidence, and
DevSecOps quality gates.

## Safety

- Production tests are read-only.
- No account, application, card, personal-information, or destructive workflow
  is automated.
- Authenticated, destructive, security, and performance scenarios use a
  controlled local mock or an explicitly authorized non-production environment.
- Never run active OWASP ZAP or load tests against SSA.gov production.

## Architecture

- `src/ssa_qa_framework`: configuration, browser/API clients, Pydantic models,
  page objects, logging, and controlled mock service.
- `tests/ui`: ten public SSA.gov UI journeys.
- `tests/api`: Playwright APIRequestContext contract, negative, boundary,
  method, and response-time tests.
- `e2e/ssa-critical.spec.js`: ten preserved JavaScript Playwright UI journeys.
- `e2e/api.spec.js` and `e2e/contracts`: JavaScript API and contract tests
  against a loopback-only mock server.
- `tests/accessibility`: axe-core WCAG 2.2 AA checks.
- `.github/workflows/devsecops-pipeline.yml`: quality, SAST, secret, SCA,
  container, UI, and authorized staging DAST jobs.

## Prerequisites

- Python 3.12 or newer
- Node.js 20 or newer
- npm
- Gitleaks
- Allure CLI for local report viewing
- Docker for container validation

## Installation

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -e '.[dev]'
.venv/bin/playwright install chromium
npm install
```

For Firefox and WebKit:

```bash
.venv/bin/playwright install firefox webkit
```

The JavaScript Playwright projects use their own browser builds. Install the
browsers configured for `npx playwright test` with:

```bash
npx playwright install chromium firefox webkit
```

## Commands

```bash
make test
make smoke
make api
make lint
make typecheck
make coverage
npm run check
npm run test:ui
npm run test:api
npm run test:contract
npm run test:routes
npm run test:all
pytest -m ui
pytest -m api
pytest -m negative
pytest -m boundary
pytest -m accessibility
pytest -m smoke
pytest -n auto
pytest --alluredir=artifacts/allure-results
allure generate artifacts/allure-results -o artifacts/allure-report --clean
allure open artifacts/allure-report
```

The Playwright JavaScript suites also publish Allure results. Run
`npm run test:all` before `npm run report` to include both the Python and
JavaScript suites in the combined Allure report.

Environment variables use the `SSA_QA_` prefix:

```bash
SSA_QA_BASE_URL=https://www.ssa.gov
SSA_QA_BROWSER=chromium
SSA_QA_HEADLESS=true
SSA_QA_TIMEOUT_MS=30000
```

## Quality and security gates

- Ruff formatting/linting and MyPy.
- Pytest and pytest-cov.
- SonarQube quality gate.
- CodeQL security-extended and Semgrep for Python and JavaScript.
- Gitleaks.
- pip-audit, npm audit, and dependency review.
- Dependabot weekly npm and Python dependency updates.
- Trivy filesystem/container scan and CycloneDX SBOM.
- Checkov and zizmor.
- OWASP ZAP passive baseline in an authorized staging environment only.

## Local CI container

Build and run the locally reproducible CI checks:

```bash
docker build -t qa-framework-ci:test -f Dockerfile .
docker run --rm qa-framework-ci:test
```

The image runs Python and JavaScript tests, lint/type checks, npm/pip audits,
SAST, workflow/IaC checks, Gitleaks, Trivy filesystem scanning, and CycloneDX
SBOM generation.

Hosted-only checks remain outside the image: CodeQL, SonarQube, GitHub
Actions action execution, and a recursive Docker image build. The container
also does not run active DAST or load tests.

CI is authoritative. Husky hooks are fast developer feedback:

```bash
npm run hooks:install
```

The pre-commit hook runs lint-staged for staged Python files, verifies the
Python environment with `pip check`, and scans staged changes with Gitleaks.
Install dependencies and Gitleaks before committing.

No security gate is considered successful unless its scan and required report
execute. Exceptions require a documented owner, justification, and expiry.

Dependabot monitors the root npm and Python manifests every Monday. Its pull
requests run the same CI quality, security, API, contract, UI, and container
gates as other changes.

The JavaScript API and contract tests use `mock-api/server.js`, which binds
only to `127.0.0.1`. They never send requests to SSA.gov. UI tests remain
read-only production checks; active security scans require explicit written
authorization and run only through the protected staging environment.

Allure reports are published to GitHub Pages by
`.github/workflows/allure-pages.yml`. Configure Pages to use GitHub Actions
in repository settings, then push to `main` or run the workflow manually.

## Limitations

- SSA.gov public routes and content can change.
- Direct HTTP retrieval may receive Akamai `403`; browser execution is the
  authoritative public-site check.
- No documented public SSA API was identified during discovery.
- API tests use a controlled local mock and are explicitly labeled as
  integration tests, not production API tests.
- SonarQube edition features, protected environments, and authorized staging
  URLs require repository configuration.

