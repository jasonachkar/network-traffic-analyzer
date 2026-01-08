from __future__ import annotations

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from network_analyzer.api.routes.health import router as health_router
from network_analyzer.api.routes.monitoring import router as monitoring_router
from network_analyzer.infra.logging import configure_logging

configure_logging()

app = FastAPI(title="network-analyzer", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router, tags=["health"])
app.include_router(monitoring_router, prefix="/monitoring", tags=["monitoring"])
