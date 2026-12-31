FROM aquasec/trivy:0.58.2 AS trivy-binary

FROM python:3.12-slim-bookworm

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PLAYWRIGHT_BROWSERS_PATH=/ms-playwright \
    PATH="/app/.local/bin:${PATH}"

WORKDIR /app
ARG GITLEAKS_VERSION=8.30.0
ARG TARGETARCH

RUN apt-get update && \
    apt-get install -y --no-install-recommends \
      ca-certificates curl git gnupg libatomic1 tar unzip && \
    curl -fsSL https://deb.nodesource.com/setup_20.x | bash - && \
    apt-get install -y --no-install-recommends nodejs && \
    rm -rf /var/lib/apt/lists/*

RUN mkdir -p /ms-playwright /usr/local/bin && \
    case "${TARGETARCH}" in \
      arm64) GITLEAKS_ARCH=arm64 ;; \
      amd64) GITLEAKS_ARCH=x64 ;; \
      *) echo "Unsupported architecture: ${TARGETARCH}" >&2; exit 1 ;; \
    esac && \
    curl -fsSL "https://github.com/gitleaks/gitleaks/releases/download/v${GITLEAKS_VERSION}/gitleaks_${GITLEAKS_VERSION}_linux_${GITLEAKS_ARCH}.tar.gz" \
      | tar -xz -C /usr/local/bin gitleaks

COPY --from=trivy-binary /usr/local/bin/trivy /usr/local/bin/trivy

COPY pyproject.toml package.json package-lock.json README.md ./
COPY src ./src
COPY tests ./tests
COPY mock-api ./mock-api
COPY e2e ./e2e
COPY performance ./performance
COPY scripts ./scripts
COPY .github ./.github
COPY Dockerfile sonar-project.properties ./

RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -e '.[dev]' pip-audit semgrep checkov zizmor && \
    npm ci && \
    playwright install --with-deps chromium && \
    npx playwright install --with-deps chromium && \
    chmod +x scripts/run-local-ci.sh

RUN addgroup --system qa && adduser --system --ingroup qa qa && \
    chown -R qa:qa /app /ms-playwright

USER qa

HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 \
  CMD ["python", "-c", "import ssa_qa_framework"]

CMD ["./scripts/run-local-ci.sh"]

