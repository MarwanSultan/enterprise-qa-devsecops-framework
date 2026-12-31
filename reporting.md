# Test Reporting

Pytest and Playwright publish test results directly to ReportPortal when
configured. Reporting is optional; tests still run without credentials.
Playwright's local HTML report remains enabled as a fallback.

## Local configuration

Set the ReportPortal server root URL, project, and API key:

```bash
export RP_ENDPOINT=http://127.0.0.1:8080
export RP_PROJECT=your_reportportal_project
export RP_API_KEY=your_reportportal_api_key
export RP_LAUNCH="Enterprise QA local"
```

Enable the Python agent explicitly:

```bash
PYTEST_ADDOPTS=--reportportal .venv/bin/pytest
```

Playwright detects the three required environment variables and adds its
ReportPortal reporter automatically:

```bash
npm run test:all
```

The JavaScript reporter appends `/api/v2` to `RP_ENDPOINT`; provide the
ReportPortal server root URL. The Python agent uses the server root URL
directly. `RP_LAUNCH` is optional.

## GitHub Actions

Configure the `REPORTPORTAL_API_KEY` repository secret and the
`REPORTPORTAL_ENDPOINT` and `REPORTPORTAL_PROJECT` repository variables.
The CI workflow enables reporting only when all required settings are present.
Forked pull requests run the tests without ReportPortal credentials. Test
results and traces are sent to the configured ReportPortal instance; Playwright
HTML reports are uploaded as CI artifacts.

## Evidence and data safety

Python failures can attach screenshots, Playwright traces, browser console
errors, failed-request summaries, and known external accessibility findings.
The Playwright agent can upload failure traces and test steps. API keys must
remain in environment variables or CI secrets. Do not include credentials,
cookies, tokens, SSNs, personal information, or sensitive payloads in test
names, logs, attachments, or test data.

See [REPORTPORTAL_SETUP.md](./REPORTPORTAL_SETUP.md) for running the local
ReportPortal Compose stack.
