"""Schemas for health and readiness probe responses."""

from __future__ import annotations

from app.schemas.base import ApiSchema


class HealthLiveResponse(ApiSchema):
    """Liveness payload — always minimal, never touches dependencies."""

    status: str = "ok"
    app: str


class HealthStatusResponse(ApiSchema):
    """Shared health payload for readiness / startup checks."""

    status: str
    checks: dict[str, str] = {}
