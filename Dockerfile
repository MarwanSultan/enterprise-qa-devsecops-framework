FROM python:3.12-slim-bookworm

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PLAYWRIGHT_BROWSERS_PATH=/ms-playwright

WORKDIR /app
RUN addgroup --system qa && adduser --system --ingroup qa qa && \
    mkdir -p /ms-playwright

COPY pyproject.toml README.md ./
COPY src ./src
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir . && \
    playwright install --with-deps chromium && \
    chown -R qa:qa /app /ms-playwright

USER qa
CMD ["pytest", "-m", "api"]

