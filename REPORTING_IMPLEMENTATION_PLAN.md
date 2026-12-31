# ReportPortal Implementation Plan

## Phase 1: Architecture Assessment

Status: Complete.

Deliverables:

- [REPORTING_ARCHITECTURE.md](./REPORTING_ARCHITECTURE.md)
- Repository/runtime/CI/reporting inventory
- Integration and security risk assessment

Exit criteria:

- Existing test runners and reporting mechanisms are documented.
- Integration points and preservation requirements are identified.
- ReportPortal deployment and agent approach is agreed at high level.

## Phase 2: ReportPortal Infrastructure

Status: Implemented and started locally.

Created:

- `compose.reportportal.yml`
- `compose.reportportal.override.yml`
- `.env.reportportal.example`
- `REPORTPORTAL_SETUP.md`
- ReportPortal deployment documentation.

Implementation:

1. Select and pin a validated set of official ReportPortal images.
2. Configure persistent volumes for database/search/platform data.
3. Add health checks and explicit dependencies.
4. Configure restart policies.
5. Bind services to loopback or approved private network interfaces.
6. Enable authentication and externalize credentials.
7. Document startup, shutdown, upgrade, backup, restore, and troubleshooting.

Validation:

- Start Compose locally.
- Verify health endpoints.
- Verify authenticated UI/API access.
- Restart and verify persistent launches/data.
- Scan images and verify no public host exposure.

Current local evidence:

- Compose configuration parses successfully.
- The stack starts with official ReportPortal 6.0.0 images.
- PostgreSQL, RabbitMQ, Gateway, UI, Jobs, and API services are running.
- ReportPortal UI returns HTTP 200.
- ReportPortal API health returns HTTP 200.
- Gateway ports are bound to `127.0.0.1`.

No credential values or production hostnames are committed.

## Phase 3: Test Framework Integration

Status: Agents are configured in both runners; live publication and failure
handling require validation against a configured ReportPortal service.

Python changes:

- Add the ReportPortal pytest agent dependency.
- Add environment-based reporter configuration.
- Publish test lifecycle, assertions, exceptions, logs, durations, and metadata.
- Attach existing screenshots/traces through approved artifact hooks.

JavaScript changes:

- Add the official compatible Playwright reporter dependency.
- Configure the reporter conditionally so normal local execution remains
  backward compatible.
- Publish suites, cases, steps, status, duration, browser metadata, logs,
  screenshots, and traces.

API changes:

- Add sanitized HTTP method, endpoint identifier, status, timing, and
  validation outcome metadata.
- Never publish secrets, cookies, PII, authorization headers, or raw sensitive
  payloads.

Validation:

- Successful, failed, skipped, and parallel test publication.
- Multiple suites and metadata publication.
- Screenshot, trace, and log attachment.
- Reporting outage behavior.

## Phase 4: Analytics and Failure Classification

Configure only features supported by the selected ReportPortal edition:

- Auto-analysis and failure grouping.
- Historical failure analysis.
- Flaky-test identification.
- Regression failure identification.
- Launch comparison and trends.
- Suite duration/performance analysis.
- Defect categorization and repeated failures.

Document which capabilities are native and which require edition/API support.
Do not present rule-based grouping as generative AI.

## Phase 5: GitHub Actions Integration

Modify the existing GitHub Actions workflows to:

1. Supply ReportPortal credentials from secrets.
2. Supply branch, commit, PR, run/build, environment, and unique launch metadata.
3. Run tests with reporting enabled.
4. Preserve reports when tests fail.
5. Upload fallback Playwright HTML and test artifacts.
6. Publish reporting outcome and quality-gate summary.
7. Prevent duplicate launches through unique execution identifiers.

Validation:

- Pull request and push launches.
- Parallel worker publication.
- Failure and success publication.
- Reporting service outage behavior.
- Duplicate launch prevention.

## Phase 6: Quality Gates

Implement configurable gates for:

- Minimum pass percentage.
- Maximum failed test count.
- Maximum critical defect count.
- Maximum flaky-test percentage.
- Minimum regression coverage.
- Maximum execution duration.

Environment-specific policy files or environment variables must define
development, staging, and production thresholds.

The gate must clearly state the failed threshold and actionable result. It
must distinguish application defects, automation failures, infrastructure
failures, and inconclusive results.

## Phase 7: Dashboards

Configure native ReportPortal dashboards for:

- QA execution and pass/fail health.
- Automation reliability and flaky tests.
- DevOps execution duration and infrastructure failures.
- Management release readiness and regression health.

Grafana is optional and only justified if native ReportPortal widgets cannot
meet a demonstrated metric requirement.

## Phase 8: Security

Implementation requirements:

- Secrets only through CI secret stores or deployment environment variables.
- Least-privilege users/tokens.
- TLS and approved network restrictions.
- Artifact redaction and retention.
- Container/dependency/image scanning.
- Audit and access-control documentation.
- Restricted-network deployment guidance.

## Phase 9: Reporting Integration Tests

Create integration tests or controlled smoke executions covering:

- Successful publication.
- Failed test publication.
- Skipped test publication.
- Screenshot, trace, and log attachment.
- Parallel execution.
- Multiple suites.
- Metadata publication.
- Authentication failure.
- Connectivity failure.
- Quality-gate evaluation.
- Secret redaction.
- Duplicate launch prevention.

Reporting failures must not corrupt test execution results unless the
configured release policy intentionally fails closed.

## Phase 10: Documentation

Create and maintain:

- `REPORTPORTAL_SETUP.md`
- `REPORTPORTAL_CONFIGURATION.md`
- `REPORTPORTAL_CI_CD_INTEGRATION.md`
- `REPORTPORTAL_DASHBOARDS.md`
- `REPORTPORTAL_QUALITY_GATES.md`
- `REPORTPORTAL_SECURITY.md`
- `REPORTPORTAL_TROUBLESHOOTING.md`

Documentation must include architecture diagrams, reproducible setup,
examples, upgrade/backup procedures, quality-gate policies, troubleshooting,
and limitations.

## Sequence and Dependencies

1. Validate official ReportPortal component compatibility.
2. Deploy infrastructure and prove persistence/security.
3. Integrate Pytest and Playwright reporters.
4. Add CI metadata and publication.
5. Configure analytics and quality gates.
6. Add integration tests.
7. Complete dashboards and documentation.

## Definition of Done

No phase is complete until it is executed and tested. ReportPortal deployment,
test publication, artifacts, analytics, CI integration, quality gates, security
controls, integration tests, and reproducible documentation must all be
demonstrated.
