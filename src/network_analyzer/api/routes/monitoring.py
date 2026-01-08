from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from network_analyzer.infra.db.models import Flow, Anomaly
from network_analyzer.infra.db.session import get_session_factory
from network_analyzer.infra.security.auth import require_bearer_token
from network_analyzer.services.capture import TsharkCapture

router = APIRouter(dependencies=[Depends(require_bearer_token)])

_capture = TsharkCapture()


def _db() -> Session:
    return get_session_factory()()


@router.post("/capture/start")
def start_capture() -> dict[str, str]:
    _capture.start()
    return {"status": "started"}


@router.post("/capture/stop")
def stop_capture() -> dict[str, str]:
    _capture.stop()
    return {"status": "stopped"}


@router.get("/flows")
def list_flows(limit: int = 200) -> list[dict]:
    db = _db()
    try:
        rows = db.scalars(select(Flow).order_by(Flow.last_seen.desc()).limit(limit)).all()
        return [
            {
                "id": r.id,
                "src_ip": r.src_ip,
                "dst_ip": r.dst_ip,
                "protocol": r.protocol,
                "dst_port": r.dst_port,
                "packets": r.packets,
                "bytes": r.bytes,
                "first_seen": r.first_seen,
                "last_seen": r.last_seen,
            }
            for r in rows
        ]
    finally:
        db.close()


@router.get("/anomalies")
def list_anomalies(limit: int = 200) -> list[dict]:
    db = _db()
    try:
        rows = db.scalars(select(Anomaly).order_by(Anomaly.created_at.desc()).limit(limit)).all()
        return [
            {
                "id": r.id,
                "created_at": r.created_at,
                "kind": r.kind,
                "severity": r.severity,
                "summary": r.summary,
                "details": r.details,
                "src_ip": r.src_ip,
                "dst_ip": r.dst_ip,
                "dst_port": r.dst_port,
                "score": r.score,
            }
            for r in rows
        ]
    finally:
        db.close()
