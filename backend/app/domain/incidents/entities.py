from pydantic import BaseModel, Field
from datetime import datetime
import uuid
from .enums import IncidentStatus, IncidentSource


class IncidentEntity(BaseModel):
    id: uuid.UUID
    text: str | None = None
    description: str | None = None
    source: IncidentSource
    status: IncidentStatus
    created_at: datetime


class IncidentCreateEntity(BaseModel):
    text: str | None = None
    description: str | None = None
    source: IncidentSource
    status: IncidentStatus


class IncidentUpdateEntity(BaseModel):
    status: IncidentStatus
