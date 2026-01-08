# Network Traffic Analyzer (tshark-backed)

A real network monitoring API:
- Captures traffic using **tshark** (Wireshark CLI)
- Aggregates flows and stores anomalies in **PostgreSQL**
- API secured by bearer token

## Run (API only)
```bash
cp .env.example .env
docker compose up --build
```

## Capture notes
Packet capture from inside Docker requires additional permissions.
For your portfolio demo, you can run the API in Docker and run capture **on the host** (recommended),
or use host networking on Linux.

### Run without Docker (host capture)
```bash
python -m venv .venv && . .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env
export DATABASE_URL="postgresql+psycopg://network-analyzer:network-analyzer@localhost:6431/network-analyzer"
alembic upgrade head
uvicorn network_analyzer.api.main:app --port 8081
```

Then call:
```bash
TOKEN="change-me"
curl -X POST "http://localhost:8081/monitoring/capture/start" -H "Authorization: Bearer $TOKEN"
```
