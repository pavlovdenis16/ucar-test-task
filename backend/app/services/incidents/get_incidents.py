from app.repositories.incidents import IncidentsRepository


class IncidentsGetService:
    def __init__(self, db_session) -> None:
        self.repository = IncidentsRepository(db_session)

    async def __call__(self, status):
        return await self.repository.get_incidents(status)
