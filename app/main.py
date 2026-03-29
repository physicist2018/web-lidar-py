from fastapi import FastAPI

from app.services.nats.nats_service import NATSService
from app.routes.auth.auth import router as auth_router
from app.db.database import init_db

app = FastAPI(title="Lidar API", version="1.0.0", redoc_url=None)
nats_service = NATSService()


app.include_router(auth_router)

@app.on_event("startup")
async def startup_event():
    await init_db()
    await nats_service.connect()

@app.get("/")
async def root():
    return {"message": "Welcome to Lidar API"}
