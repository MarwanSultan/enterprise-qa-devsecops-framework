FROM python:3.12-slim-bookworm

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PLAYWRIGHT_BROWSERS_PATH=/ms-playwright \
    SSA_QA_HEADLESS=true

WORKDIR /app

RUN apt-get update && \
    apt-get install -y --no-install-recommends \
      ca-certificates curl git gnupg libatomic1 tar unzip && \
    curl -fsSL https://deb.nodesource.com/setup_20.x | bash - && \
    apt-get install -y --no-install-recommends nodejs && \
    rm -rf /var/lib/apt/lists/*

COPY pyproject.toml package.json package-lock.json playwright.config.js README.md ./
COPY src ./src
COPY tests ./tests
COPY mock-api ./mock-api
COPY e2e ./e2e
COPY scripts ./scripts

RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -e '.[dev]' pip-audit && \
    npm ci && \
    playwright install --with-deps chromium && \
    npx playwright install --with-deps && \
    chmod +x scripts/run-local-ci.sh

RUN addgroup --system qa && adduser --system --ingroup qa qa && \
    chown -R qa:qa /app /ms-playwright

USER qa

HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 \
  CMD ["python", "-c", "import ssa_qa_framework"]

CMD ["./scripts/run-local-ci.sh"]

