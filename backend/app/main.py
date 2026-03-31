from fastapi import FastAPI

from backend.app.api.v1.endpoints.health import router as health_router

app: FastAPI = FastAPI(
    title="BAHURAKSHA API",
    version="0.1.0",
    description="Predictive flood and landslide early warning API",
)

app.include_router(health_router, prefix="/api/v1", tags=["health"])


@app.get("/")
async def root() -> dict[str, str]:
    return {"message": "BAHURAKSHA API is running"}
