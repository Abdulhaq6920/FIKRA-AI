"""Schemas for organization user management (admin API)."""

from __future__ import annotations

import uuid
from datetime import datetime
from typing import Literal

from pydantic import EmailStr, Field, model_validator

from app.schemas.base import ApiSchema

AdminRole = Literal["admin", "member"]


class AdminUserOut(ApiSchema):
    """A user as seen by an organization admin. Never includes credentials."""

    id: uuid.UUID
    email: str
    full_name: str
    role: AdminRole
    is_active: bool
    account_status: str
    is_platform_admin: bool
    joined_at: datetime
    is_self: bool


class AdminUserListResponse(ApiSchema):
    items: list[AdminUserOut]
    total: int
    page: int
    page_size: int


class AdminMemberOut(ApiSchema):
    """A member row as surfaced on the admin overview and member list."""

    id: uuid.UUID
    full_name: str
    email: str
    role: str
    status: str
    joined_at: datetime


class AdminMemberListOut(ApiSchema):
    items: list[AdminMemberOut]
    total: int
    page: int
    page_size: int


class AdminUserCreate(ApiSchema):
    email: EmailStr
    full_name: str = Field(min_length=1, max_length=255)
    password: str = Field(min_length=8, max_length=128)
    role: AdminRole = "member"


class AdminUserUpdate(ApiSchema):
    full_name: str | None = Field(default=None, min_length=1, max_length=255)
    role: AdminRole | None = None
    is_active: bool | None = None

    @model_validator(mode="after")
    def require_at_least_one_field(self) -> AdminUserUpdate:
        if self.full_name is None and self.role is None and self.is_active is None:
            raise ValueError("At least one field must be provided.")
        return self


class AdminPasswordReset(ApiSchema):
    new_password: str = Field(min_length=8, max_length=128)
