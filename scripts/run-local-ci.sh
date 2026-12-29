#!/usr/bin/env sh
set -eu

echo "== Python quality and tests ==" 
ruff check src tests
ruff format --check src tests
mypy src
pytest tests/api tests/security -q
pytest tests/ui tests/accessibility -q

echo "== JavaScript quality, API, contract, route, and UI tests ==" 
npm run check
npm run test:api
npm run test:contract
npm run test:routes
npm run test:ui -- --project=chromium

echo "== Dependency security ==" 
pip-audit --progress-spinner off
npm audit --audit-level=high

echo "== SAST, workflow, secret, and IaC checks ==" 
semgrep ci --config p/python --config p/javascript --config p/owasp-top-ten
zizmor .github/workflows
gitleaks detect --source . --no-banner
checkov -d . --framework github_actions,dockerfile --quiet --compact

echo "== Filesystem security and SBOM ==" 
mkdir -p artifacts
trivy fs --severity CRITICAL,HIGH --exit-code 1 .
trivy fs --format cyclonedx --output artifacts/sbom.cdx.json .

echo "Local CI checks complete."
