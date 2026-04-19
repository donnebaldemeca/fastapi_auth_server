from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pydantic import BaseModel

from app.api.v1.api import api_router as api_router_v1
from app.api.health.router import router as health_router

def create_app() -> FastAPI:
    app = FastAPI()

    app.include_router(
        api_router_v1,
        prefix="/api/v1"
    )

    app.include_router(
        health_router,
        prefix="/health",
        tags=["Health"]
    )

       
    return app


app = create_app()

