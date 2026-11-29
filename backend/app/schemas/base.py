"""Shared base model configuration for API schemas."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict


class ApiSchema(BaseModel):
    """Base API schema that retains fields added by newer clients or servers."""

    model_config = ConfigDict(extra="allow")
