from sqlalchemy import Column, String, DateTime
from sqlalchemy.dialects.postgresql import ENUM
from sqlalchemy.sql import func

from app.domain.base import Base

from .enums import IncidentStatus, IncidentSource


class Incident(Base):
    __tablename__ = "incidents"

    text = Column(String, nullable=True)
    description = Column(String, nullable=True)
    status = Column(
        ENUM(IncidentStatus, name="incident_status"),
        default=IncidentStatus.NEW,
        nullable=False
    )
    source = Column(
        ENUM(IncidentSource, name="incident_source"),
        nullable=False
    )
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
