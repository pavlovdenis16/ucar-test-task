from app.domain.incidents import Incident, IncidentCreateEntity
from app.repositories.incidents import IncidentsRepository


class IncidentCreateService:
    def __init__(self, db_session) -> None:
        self.repository = IncidentsRepository(db_session)

    async def __call__(self, incident_data: IncidentCreateEntity) -> Incident:
        return await self.repository.create_incident(incident_data.dict())
