"""Pydantic schemas for document management endpoints."""

from __future__ import annotations

import uuid
from datetime import datetime

from pydantic import Field

from app.schemas.base import ApiSchema


class DocumentOut(ApiSchema):
    id: uuid.UUID
    title: str
    original_filename: str
    mime_type: str
    file_size_bytes: int
    status: str
    access_level: str
    page_count: int | None
    chunk_count: int
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class DocumentListResponse(ApiSchema):
    items: list[DocumentOut]
    total: int
    page: int
    page_size: int


class BlobUploadFinalize(ApiSchema):
    """Metadata for a file uploaded directly to Vercel Blob by the browser."""

    pathname: str = Field(min_length=1, max_length=950)
    original_filename: str = Field(min_length=1, max_length=512)
    size_bytes: int = Field(ge=1)


class ProcessingJobOut(ApiSchema):
    id: uuid.UUID
    document_id: uuid.UUID
    status: str
    attempt_number: int
    error_type: str | None
    error_message: str | None
    started_at: datetime | None
    completed_at: datetime | None

    model_config = {"from_attributes": True}


class ReindexResponse(ApiSchema):
    """Accepted re-index job acknowledgement."""

    task_id: str
    status: str
