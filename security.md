# Security

## Controls

- Read-only production test scope.
- Pydantic configuration and model validation.
- Secret detection through Gitleaks.
- CodeQL and Semgrep SAST.
- SonarQube quality and security hotspot review.
- pip-audit, npm audit, and Dependency Review.
- Dependabot-managed weekly npm and Python dependency updates.
- Trivy filesystem/container scans and CycloneDX SBOM.
- Checkov and zizmor.
- OWASP ZAP passive baseline in authorized staging.
- Least-privilege workflow permissions and protected staging environment.
- Loopback-only mock API for API and contract testing.

## Exceptions

Every exception must record owner, rationale, affected finding, expiration,
and compensating control. No exception is allowed to hide an unexecuted
mandatory scan.

## Compliance boundary

Tool integration does not claim FedRAMP authorization, FISMA compliance, ATO,
or formal NIST compliance. Formal compliance and penetration testing require
authorized assessors.

