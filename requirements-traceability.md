# Requirements Traceability

| Requirement | Implementation | Validation |
|---|---|---|
| Run Python API, security, UI, and accessibility tests plus JavaScript API, contract, route, and UI tests in CI | `.github/workflows/devsecops-pipeline.yml` | Python and Playwright jobs run the full suites and fail on test errors |
| Run all UI tests headless in CI | `playwright.config.js`; `SSA_QA_HEADLESS=true` in the Python job | `npm run test:all`; `SSA_QA_HEADLESS=true .venv/bin/pytest tests/ui tests/accessibility -q` |
| Preserve ten critical SSA.gov UI journeys | `e2e/ssa-critical.spec.js` and `tests/ui/test_ssa_public.py` | `npm run test:ui -- --project=chromium`; test discovery shows ten IDs |
| Validate parameterized, negative, and boundary SSA.gov search input behavior | `e2e/ssa-search-smoke.spec.js` | `npx playwright test e2e/ssa-search-smoke.spec.js --project=chromium` |
| Add JavaScript API testing | `e2e/api.spec.js` | `npm run test:api` |
| Add JavaScript contract testing | `e2e/contracts/item.contract.spec.js` | `npm run test:contract` |
| Add parameterized route-call testing | `e2e/routes.spec.js` | `npm run test:routes` |
| Keep API tests off production | `mock-api/server.js`, loopback-only `127.0.0.1` binding | API tests use the local Playwright `baseURL` |
| Preserve Husky developer hooks | `.husky/pre-commit`, `.husky/commit-msg`, `.husky/pre-push` | Run `npm run hooks:install`; execute the hooks and confirm lint-staged, dependency, type/test, and secret checks |
| Audit project dependencies | `pip-audit` in an isolated Python environment and `npm audit` in `.github/workflows/devsecops-pipeline.yml` | Python audit fails on known vulnerabilities; npm audit fails at high severity |
| Automate dependency updates | `.github/dependabot.yml` | Weekly npm and pip update PRs run the mandatory CI workflow |
| Publish Python and JavaScript test results to ReportPortal when configured | `pytest-reportportal`, `@reportportal/agent-js-playwright`, `playwright.config.js`, `.github/workflows/devsecops-pipeline.yml` | Run Pytest with all `RP_*` settings and `PYTEST_ADDOPTS=--reportportal`; run Playwright with `RP_ENDPOINT`, `RP_PROJECT`, and `RP_API_KEY`; verify the Playwright HTML report remains generated |
| Keep ReportPortal credentials out of source while allowing credential-free CI | GitHub secret `REPORTPORTAL_API_KEY`; repository variables `REPORTPORTAL_ENDPOINT` and `REPORTPORTAL_PROJECT`; environment-only local configuration | Inspect workflow configuration and verify forked PRs run without publishing credentials |
| Preserve pytest case identifiers and attach failure evidence through ReportPortal | `tests/conftest.py`, `tests/ui`, `tests/api`, `tests/accessibility`, `tests/security` | Run focused Pytest suites with reporting enabled; confirm IDs and failure attachments in a configured ReportPortal launch |
| Enforce core CI gates | `.github/workflows/devsecops-pipeline.yml` and `pipeline.md` | Python/Playwright tests, quality checks, and dependency audits must pass |
