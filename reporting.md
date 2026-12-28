# Reporting

Run:

```bash
pytest --alluredir=artifacts/allure-results
allure generate artifacts/allure-results -o artifacts/allure-report --clean
allure open artifacts/allure-report
```

Allure includes test IDs, severity, feature/story classification, duration,
failure traces, screenshots, and Playwright traces. Redact credentials,
cookies, tokens, SSNs, and personal information before retaining evidence.

