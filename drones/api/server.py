from fastapi import FastAPI
from .endpoints import router

app = FastAPI(title="Drone Mission Framework API")
app.include_router(router, prefix="/mission")