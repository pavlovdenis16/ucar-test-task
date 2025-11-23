from fastapi import FastAPI


from app.api import api_router
from app.api.errors.exception_manager import manage_api_exceptions

app = FastAPI()
app.include_router(router=api_router)

manage_api_exceptions(app=app)
