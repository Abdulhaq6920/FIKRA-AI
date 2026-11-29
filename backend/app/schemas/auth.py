"""Pydantic schemas for authentication endpoints."""

from __future__ import annotations

import uuid

from pydantic import EmailStr, Field, field_validator

from app.schemas.base import ApiSchema


class RegisterRequest(ApiSchema):
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)
    full_name: str = Field(min_length=1, max_length=255)
    organization_id: uuid.UUID

    @field_validator("password")
    @classmethod
    def password_strength(cls, v: str) -> str:
        if not any(c.isdigit() for c in v):
            raise ValueError("Password must contain at least one number.")
        if not any(c.isupper() for c in v):
            raise ValueError("Password must contain at least one uppercase letter.")
        return v


class LoginRequest(ApiSchema):
    email: EmailStr
    password: str = Field(min_length=1, max_length=128)
    organization_id: uuid.UUID


class TokenResponse(ApiSchema):
    access_token: str
    token_type: str = "bearer"
    expires_in: int  # seconds


class RefreshRequest(ApiSchema):
    refresh_token: str


class PasswordResetInitRequest(ApiSchema):
    email: EmailStr
    organization_id: uuid.UUID


class PasswordResetCompleteRequest(ApiSchema):
    token: str
    new_password: str = Field(min_length=8, max_length=128)

    @field_validator("new_password")
    @classmethod
    def password_strength(cls, v: str) -> str:
        if not any(c.isdigit() for c in v):
            raise ValueError("Password must contain at least one number.")
        if not any(c.isupper() for c in v):
            raise ValueError("Password must contain at least one uppercase letter.")
        return v


class UserPublic(ApiSchema):
    id: uuid.UUID
    email: str
    full_name: str
    status: str
    is_platform_admin: bool
    organization_role: str | None = None

    model_config = {"from_attributes": True}


# ---------------------------------------------------------------------------
# Public sign-up context
# ---------------------------------------------------------------------------


class PublicOrganization(ApiSchema):
    """An organization that accepts public self-registration (name + id)."""

    id: uuid.UUID
    name: str


class SignupOptionsResponse(ApiSchema):
    organizations: list[PublicOrganization]
