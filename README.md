# Enterprise QA and DevSecOps Framework

Production-safe Playwright and Pytest framework for public SSA.gov journeys,
controlled API contract tests, accessibility checks, ReportPortal reporting,
and DevSecOps quality gates.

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
- `.github/workflows/devsecops-pipeline.yml`: the basic Python and Playwright
  CI jobs.

## Prerequisites

- Python 3.12 or newer
- Node.js 20 or newer
- npm
- Gitleaks for the local pre-commit hook
- Docker for the optional local CI image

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

UI suites run headless by default, and CI explicitly enforces headless mode
for Python browser tests. Local Python debugging can opt into a visible
browser with `SSA_QA_HEADLESS=false`.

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
```

## ReportPortal reporting

ReportPortal is optional for local runs. Configure the ReportPortal server
root URL, project, and API key in the environment. The Python agent also
requires the `--reportportal` option; the JavaScript Playwright reporter is
enabled automatically when all three settings are present. The Playwright
HTML report remains available locally.

```bash
export RP_ENDPOINT=http://127.0.0.1:8080
export RP_PROJECT=your_reportportal_project
export RP_API_KEY=your_reportportal_api_key
export RP_LAUNCH="Enterprise QA local"

PYTEST_ADDOPTS=--reportportal .venv/bin/pytest
npm run test:all
```

The JavaScript agent appends `/api/v2` to `RP_ENDPOINT`; provide the server
root URL, not an API URL. Do not commit API keys. For local server setup, see
[REPORTPORTAL_SETUP.md](./REPORTPORTAL_SETUP.md). For GitHub Actions, configure
the `REPORTPORTAL_API_KEY` secret and `REPORTPORTAL_ENDPOINT` and
`REPORTPORTAL_PROJECT` repository variables. Reporting is skipped when the
secret is unavailable, including for forked pull requests.

Environment variables use the `SSA_QA_` prefix:

```bash
SSA_QA_BASE_URL=https://www.ssa.gov
SSA_QA_BROWSER=chromium
SSA_QA_HEADLESS=true
SSA_QA_TIMEOUT_MS=30000
```

## CI checks

- Ruff lint/format checks and MyPy.
- The complete Pytest suite with coverage enforcement.
- JavaScript syntax checks and the complete headless Playwright suite.
- `pip-audit` and `npm audit`.
- Optional ReportPortal results and a Playwright HTML artifact.
- Gitleaks remains in the local staged-file pre-commit hook, not hosted CI.

## Local CI container

Build and run the locally reproducible CI checks:

```bash
docker build -t qa-framework-ci:test -f Dockerfile .
docker run --rm qa-framework-ci:test
```

Firefox in the image requires the Docker host to support unprivileged Linux
user namespaces. If Docker Desktop reports `clone() EPERM`, keep the browser
sandbox enabled and run the complete workflow with `act` or GitHub Actions, or
use a host that permits user namespaces.

### Docker/act recovery

If a local `act` run fails while copying `resolv.conf` or reports a read-only
filesystem, Docker Desktop or the Docker VM has likely exhausted disk capacity
or retained stale containers. First free at least several gigabytes on macOS,
restart Docker Desktop, and verify that containers can write:

```bash
docker run --rm alpine:3.20 sh -c 'touch /tmp/docker-write-test'
docker ps -a
docker system df
```

Review the container/volume output before pruning. Re-run the local workflow
after the writable-container check succeeds.

The image runs the same core Python/Playwright checks and dependency audits as
hosted CI. It does not run Gitleaks; that remains a developer pre-commit hook.

CI is authoritative. Husky hooks are fast developer feedback:

```bash
npm run hooks:install
```

The pre-commit hook runs lint-staged for staged Python files, verifies the
Python environment with `pip check`, and scans staged changes with Gitleaks.
Install dependencies and Gitleaks before committing.

Core CI fails when quality checks, tests, or dependency audits fail.

Dependabot monitors the root npm and Python manifests every Monday. Its pull
requests run the same core CI checks as other changes.

The JavaScript API and contract tests use `mock-api/server.js`, which binds
only to `127.0.0.1`. They never send requests to SSA.gov. UI tests remain
read-only production checks; no active security scans run in CI.

## Limitations

- SSA.gov public routes and content can change.
- Direct HTTP retrieval may receive Akamai `403`; browser execution is the
  authoritative public-site check.
- No documented public SSA API was identified during discovery.
- API tests use a controlled local mock and are explicitly labeled as
  integration tests, not production API tests.
- Live ReportPortal publication requires repository secrets and variables.

