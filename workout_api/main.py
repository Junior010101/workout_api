from fastapi import FastAPI
from fastapi_pagination import add_pagination
from uvicorn import run

from workout_api.routers import router

api = FastAPI(title="WorkoutApi")
add_pagination(api)
api.include_router(router)

if __name__ == "__main__":
    run(
        "main:api",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info",
    )
