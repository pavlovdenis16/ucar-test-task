from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories import get_db_session

# sqlalchemy
async_db_session: AsyncSession = Depends(get_db_session)
