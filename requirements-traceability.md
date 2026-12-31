# Requirements Traceability

| Requirement | Implementation | Validation |
|---|---|---|
| Run Python API, security, UI, and accessibility tests plus JavaScript API, contract, route, and UI tests in CI | `.github/workflows/devsecops-pipeline.yml`, `.github/workflows/playwright.yml` | Required test jobs run all project test groups and fail on test errors |
| Preserve ten critical SSA.gov UI journeys | `e2e/ssa-critical.spec.js` and `tests/ui/test_ssa_public.py` | `npm run test:ui -- --project=chromium`; test discovery shows ten IDs |
| Validate parameterized, negative, and boundary SSA.gov search input behavior | `e2e/ssa-search-smoke.spec.js` | `npx playwright test e2e/ssa-search-smoke.spec.js --project=chromium` |
| Add JavaScript API testing | `e2e/api.spec.js` | `npm run test:api` |
| Add JavaScript contract testing | `e2e/contracts/item.contract.spec.js` | `npm run test:contract` |
| Add parameterized route-call testing | `e2e/routes.spec.js` | `npm run test:routes` |
| Keep API tests off production | `mock-api/server.js`, loopback-only `127.0.0.1` binding | API tests use the local Playwright `baseURL` |
| Preserve Husky developer hooks | `.husky/pre-commit`, `.husky/commit-msg`, `.husky/pre-push` | Run `npm run hooks:install`; execute the hooks and confirm lint-staged, dependency, type/test, and secret checks |
| Integrate SAST | CodeQL and Semgrep in `.github/workflows/devsecops-pipeline.yml` | Mandatory workflow jobs scan Python and JavaScript |
| Integrate dependency scanning | `pip-audit` and `npm audit` in the dependency-security job | Mandatory workflow job exits non-zero for high findings |
| Automate dependency updates | `.github/dependabot.yml` | Weekly npm and pip update PRs run the mandatory CI workflow |
| Integrate code quality analysis | SonarQube scan and quality gate; `sonar-project.properties` | Mandatory Sonar job and quality gate |
| Integrate container security | Trivy filesystem/image scans and CycloneDX SBOM | Mandatory container job exits non-zero for critical/high findings |
| Enforce measurable CI/CD gates | `.github/workflows/devsecops-pipeline.yml` and `pipeline.md` | Required status checks and explicit pass/fail thresholds |
| Prevent active production security scans | Manual DAST input, protected `staging` environment, staging URL gate | DAST job only runs on manual dispatch with a supplied target |
