# Architecture

## Runtime components

`Settings` loads environment-specific configuration through Pydantic.
`playwright_browser` creates a selected browser, and `new_context` isolates
browser state per test. Page objects expose accessible locators and page
behavior. `APIClient` uses Playwright `APIRequestContext`.

The controlled mock server is a standard-library HTTP service. It implements
GET, POST, PUT, PATCH, and DELETE for contract, negative, boundary, and
response-time testing. It is not an SSA.gov API.

## Evidence

Each test uses isolated browser context. Failures capture full-page
screenshots and Playwright traces. Allure IDs classify tests. Sensitive values
must be redacted before artifacts are retained.

## Security boundaries

Production tests only read public pages. Controlled mock tests can exercise
authenticated or destructive behavior only in a local test service. DAST and
performance testing require explicitly authorized non-production targets.

