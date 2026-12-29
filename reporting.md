# Reporting

Run:

```bash
pytest --alluredir=artifacts/allure-results
allure generate artifacts/allure-results -o artifacts/allure-report --clean
allure open artifacts/allure-report
```

The combined report includes Pytest and Playwright results:

```bash
npm run test:all
.venv/bin/pytest --alluredir=artifacts/allure-results
npm run report
npm run report:open
```

Allure includes test IDs, severity, feature/story classification, duration,
failure traces, screenshots, Playwright traces, build/commit metadata,
executor details, failure categories, browser console errors, failed-request
summaries, and historical trends. The report generator carries prior report
history into the next report.

Redact credentials, cookies, tokens, SSNs, and personal information before
retaining evidence.

## GitHub Pages publication

The `.github/workflows/allure-pages.yml` workflow builds the combined Allure
report and publishes `artifacts/allure-report` to GitHub Pages on pushes to
`main` or manual dispatch.

Repository setup:

1. Open repository **Settings** > **Pages**.
2. Set **Source** to **GitHub Actions**.
3. Ensure Pages is permitted for the repository.
4. Push to `main` or run the **Publish Allure report** workflow manually.

The workflow publishes test failures as report data rather than preventing
report generation. Test status is visible in the report manifest and workflow
summary. Quality gates remain in the DevSecOps workflow.

