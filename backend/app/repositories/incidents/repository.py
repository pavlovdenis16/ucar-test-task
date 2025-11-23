from sqlalchemy import select, insert, update

from app.domain.incidents import Incident


class IncidentsRepository:
    def __init__(self, db_session) -> None:
        self.session = db_session

    async def get_incidents(self, status):
        query = select(Incident)
        if status:
            query = query.where(Incident.status == status)
        result = await self.session.execute(query)
        return result.scalars().all()

    async def create_incident(self, create_data: dict) -> Incident:
        result = await self.session.execute(
            insert(Incident)
            .values(**create_data)
            .returning(Incident)
        )
        await self.session.commit()
        return result.scalar_one()

    async def update_incident(self, incident_id: int, update_data: dict) -> Incident:
        result = await self.session.execute(
            update(Incident)
            .where(Incident.id == incident_id)
            .values(**update_data)
            .returning(Incident)
        )
        await self.session.commit()
        return result.scalar_one_or_none()
