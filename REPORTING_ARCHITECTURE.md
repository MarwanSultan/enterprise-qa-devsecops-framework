# ReportPortal Reporting Architecture Assessment

## 1. Repository Assessment

### Technology and test architecture

- Python 3.12+ is the primary test framework runtime.
- Pytest is the Python test runner, with Playwright's synchronous Python API.
- JavaScript/Node.js 20 provides a second Playwright test layer through
  `@playwright/test`.
- The repository contains controlled API tests, contract tests, route-call
  tests, ten SSA.gov critical UI journeys, accessibility tests, and security
  control tests.
- Pytest fixtures manage Playwright browser/context lifecycle, API clients,
  mock API lifecycle, screenshots, and traces.
- The JavaScript Playwright configuration starts a loopback-only mock API and
  runs API, contract, route, and UI suites.

### Existing reporting

- Python tests use Allure decorators and can emit Allure results.
- Pytest failure handling captures screenshots and Playwright traces.
- JavaScript Playwright produces HTML reports, test traces on retry, and
  Playwright test artifacts.
- GitHub Actions uploads coverage, Allure/Playwright evidence, reports, and
  container/SBOM artifacts.
- ReportPortal should be additive. Allure and Playwright HTML reports should
  remain available as fallback evidence.

### CI/CD and containerization

- GitHub Actions is the current CI/CD platform.
- The main DevSecOps workflow runs quality checks, tests, SAST, dependency
  analysis, SonarQube, container/SBOM checks, and staging-only DAST/k6.
- A Dockerfile builds a Python/Node Playwright CI image and a local CI runner.
- No Docker Compose deployment exists in the repository.
- No `.env` example or ReportPortal deployment configuration exists.

## 2. ReportPortal Integration Architecture

```mermaid
flowchart LR
    Dev[Developer or GitHub Actions] --> P[Python/Pytest]
    Dev --> J[JavaScript Playwright]
    P --> A[Pytest ReportPortal agent]
    J --> B[Playwright ReportPortal reporter]
    A --> RP[ReportPortal API]
    B --> RP
    RP --> DB[(ReportPortal storage)]
    RP --> UI[ReportPortal dashboard]
    RP --> Gate[CI quality gate]
    Gate --> Status[Pipeline pass/fail summary]
```

The reporting integration should use ReportPortal agents directly rather than
importing HTML or Allure output. This preserves test lifecycle events,
assertions, metadata, attachments, duration, and parallel-worker behavior.

### Python/Pytest

Use the official compatible ReportPortal pytest agent. Integration should be
environment-optional so local tests remain backward compatible.

Recommended integration points:

- `tests/conftest.py` for shared metadata and lifecycle behavior.
- `pyproject.toml` for agent configuration or optional dependencies.
- `src/ssa_qa_framework/browser.py` for artifact path interoperability.
- CI workflow steps to supply launch metadata and secrets.

### JavaScript/Playwright

Use the official compatible ReportPortal Playwright reporter. It should be
configured as an additional reporter or selected by environment.

Recommended integration points:

- `playwright.config.js` reporter configuration.
- Existing Playwright `use` configuration for trace settings.
- CI workflow steps for launch metadata and credentials.

The JavaScript suite has a loopback mock API, so API/contract route reporting
must never contain production credentials or sensitive payloads.

## 3. Metadata and Artifact Strategy

Every launch should carry:

- Branch and commit SHA.
- Pull request number or identifier when available.
- GitHub Actions run and build number.
- Execution environment: local, development, staging, or CI.
- Framework, browser, operating system, and build metadata.
- Unique execution identifier to prevent launch collisions.

Failures may attach:

- Screenshots.
- Playwright traces.
- Relevant test logs.
- Sanitized API request/response summaries.

Secrets, cookies, tokens, authorization headers, PII, and sensitive payload
fields must be redacted before publication.

## 4. Infrastructure Architecture

The Phase 2 deployment should use Docker Compose and official ReportPortal
images. Exact compatible image tags must be selected and validated together
before deployment rather than assumed from a single component's latest tag.

Required infrastructure properties:

- Persistent database, search, and ReportPortal data volumes.
- Explicit service dependencies and health checks.
- Restart policies appropriate for local/CI environments.
- Environment-variable configuration.
- Authentication enabled and no public exposure by default.
- Least-privilege network placement and restricted host bindings.
- Backup, restore, upgrade, and retention procedures.

No Kubernetes deployment is planned.

## 5. CI/CD Integration

Reporting should run after tests in the existing GitHub Actions workflows.
Results must publish even when tests fail. CI artifacts should remain available
as fallback evidence.

The pipeline must distinguish:

- Test assertion/application failures.
- Automation/framework failures.
- Infrastructure/service failures.
- Inconclusive or interrupted executions.
- Flaky failures identified by ReportPortal history.

Reporting-service outages require configurable behavior. Release-critical
pipelines should default to fail closed; developer-only pipelines may choose
an explicit warning policy.

## 6. Quality Gates

Quality gates should consume ReportPortal launch outcomes or a documented
ReportPortal API summary. Initial thresholds should be configurable for
development, staging, and production. Candidate metrics include pass
percentage, failed test count, critical defect count, flaky percentage,
required regression coverage, and duration.

No failed test should be automatically classified as a product defect.
ReportPortal auto-analysis may group failures, but classification requires
reviewable rules or supported platform capabilities.

## 7. Security and Compliance

- Store ReportPortal credentials and API tokens in CI secrets.
- Never commit credentials or `.env` files.
- Restrict ReportPortal to approved networks.
- Use TLS at the deployment boundary.
- Validate and scan container images.
- Apply retention and access-control policies.
- Redact secrets and sensitive test data.
- Document government/restricted-network limitations.
- Do not assume cloud-hosted ReportPortal is authorized for government workloads.

## 8. Existing Functionality to Preserve

- The ten critical SSA.gov UI journeys.
- Existing Husky hooks.
- Python/Pytest test discovery and fixtures.
- JavaScript Playwright test suites.
- Allure reporting.
- Playwright HTML reporting.
- Failure screenshots and trace capture.
- CI artifact uploads.
- Loopback-only API/contract testing.
- Existing SAST, dependency, Sonar, container, and IaC gates.

## 9. Phase 1 Risks and Decisions

| Area | Assessment | Required decision |
|---|---|---|
| Dual runtimes | Python/Pytest and JavaScript Playwright coexist | Add independent agents/reporters and a shared launch identifier |
| ReportPortal versions | Component compatibility must be validated | Pin a compatible tested stack in Phase 2 |
| Reporting outage | CI must not silently become green | Configure explicit fail-open/fail-closed policy |
| Sensitive artifacts | Screenshots/logs may contain sensitive data | Implement allowlists and redaction |
| Active production scans | DAST/k6 remain explicitly authorized | Reporting integration must not expand execution scope |
| Analytics features | Edition/API capabilities vary | Verify supported auto-analysis and dashboard features |

## 10. Phase 1 Outcome

Repository discovery is complete. The recommended approach is an additive
integration: retain Allure and Playwright HTML evidence, introduce
ReportPortal agents/reporters, deploy ReportPortal with Docker Compose, and
consume launch outcomes in configurable CI quality gates.

No framework or CI implementation files were modified during this phase.
