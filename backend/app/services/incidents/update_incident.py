import uuid

from app.domain.incidents import Incident, IncidentUpdateEntity
from app.repositories.incidents import IncidentsRepository


class IncidentUpdateService:
    def __init__(self, db_session) -> None:
        self.repository = IncidentsRepository(db_session)

    async def __call__(self, id: uuid.UUID, incident_data: IncidentUpdateEntity) -> Incident:
        return await self.repository.update_incident(id, incident_data.dict())
