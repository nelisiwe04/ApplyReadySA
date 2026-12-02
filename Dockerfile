FROM python:3.12-slim

WORKDIR /app
COPY . /app

RUN apt-get update \
    && apt-get install -y --no-install-recommends gosu \
    && rm -rf /var/lib/apt/lists/* \
    && mkdir -p /data \
    && useradd --system --uid 10001 --create-home appuser \
    && chown -R appuser:appuser /app /data \
    && chmod +x /app/docker-entrypoint.sh

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    APPLYREADY_HOST=0.0.0.0 \
    APPLYREADY_SECURE_COOKIE=1 \
    APPLYREADY_DB=/data/applyready.db

EXPOSE 8000
ENTRYPOINT ["/app/docker-entrypoint.sh"]

