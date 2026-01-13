FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    curl ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Copy shared package first
COPY shared-security-core /app/shared-security-core

COPY network-traffic-analyzer/pyproject.toml /app/pyproject.toml
COPY network-traffic-analyzer/src /app/src
RUN pip install --no-cache-dir -U pip && pip install --no-cache-dir -e ".[dev]"
COPY network-traffic-analyzer/alembic.ini /app/alembic.ini
COPY network-traffic-analyzer/alembic /app/alembic
COPY network-traffic-analyzer/scripts /app/scripts

EXPOSE 8081

CMD ["uvicorn", "network_analyzer.api.main:app", "--host", "0.0.0.0", "--port", "8081"]
