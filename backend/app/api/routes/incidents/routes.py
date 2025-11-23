import uuid

from fastapi import APIRouter, HTTPException, status, Response
from sqlalchemy.ext.asyncio import AsyncSession

from app.dependencies import async_db_session
from app.services.incidents import IncidentsGetService, IncidentCreateService, IncidentUpdateService
from app.domain.incidents import IncidentCreateEntity, IncidentUpdateEntity, Incident, IncidentStatus
from app.api.errors.exceptions import HTTP404NotFoundError

router = APIRouter(prefix="/incidents", tags=["incidents"])


@router.get("/")
async def get_incidents(
        status: IncidentStatus | None = None,
        db_session: AsyncSession = async_db_session,
):
    service = IncidentsGetService(db_session=db_session)
    return await service(status=status)


@router.post("/")
async def create_incident(
        incident_data: IncidentCreateEntity,
        db_session: AsyncSession = async_db_session,
):
    service = IncidentCreateService(db_session=db_session)
    return await service(incident_data=incident_data)


@router.patch("/{id}")
async def update_incident(
        id: uuid.UUID,
        incident_data: IncidentUpdateEntity,
        db_session: AsyncSession = async_db_session,
):
    service = IncidentUpdateService(db_session=db_session)
    result = await service(id=id, incident_data=incident_data)
    if result is None:
        raise HTTP404NotFoundError
    return result
