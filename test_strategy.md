# Test Strategy

## Layers

- **UI:** ten public SSA.gov journeys, Chromium by default, with cross-browser
  configuration available.
- **API:** controlled local mock contract tests using Playwright
  APIRequestContext.
- **Accessibility:** axe-core WCAG 2.2 A/AA checks.
- **Negative:** invalid resources and payloads.
- **Boundary:** minimum/maximum valid values and adjacent invalid values.
- **Security:** controlled mock validation and local staged-file secret
  scanning.
- **Performance:** response-time guardrail in API tests.

## Production behavior

The framework does not submit applications, claim benefits, access accounts,
change personal information, or create real cards. Browser tests stop at
public information pages.

## Traceability

Pytest `tc_id` markers and Playwright test titles map tests to user journeys.
Test IDs are listed in `test_design.md`.

