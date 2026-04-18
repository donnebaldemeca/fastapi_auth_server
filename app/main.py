from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pydantic import BaseModel

from app.api.routes.health import router as health_router
from app.api.routes.v1.auth.auth import router as auth_router
from app.api.routes.v1.auth.device_auth import router as device_auth_router
from app.api.routes.v1.token.token import router as token_router
from app.api.routes.v1.token.revoke import router as revoke_router
from app.api.routes.v1.token.introspect import router as introspect_router
from app.api.routes.v1.oidc.well_known import router as well_known_router
from app.api.routes.v1.oidc.userinfo import router as userinfo_router
from app.api.routes.v1.account.account import router as account_router
from app.api.routes.v1.account.register import router as register_router
from app.api.routes.v1.session.logout import router as logout_router
from app.api.routes.v1.session.backchannel_logout import router as backchannel_logout_router
from app.api.routes.v1.recovery.forgot_password import router as forgot_password_router

def create_app() -> FastAPI:
    app = FastAPI()

    app.include_router(health_router)
    app.include_router(auth_router)
    app.include_router(device_auth_router)
    app.include_router(token_router)
    app.include_router(revoke_router)
    app.include_router(introspect_router)
    app.include_router(well_known_router)
    app.include_router(userinfo_router)
    app.include_router(account_router)
    app.include_router(register_router)
    app.include_router(logout_router)
    app.include_router(backchannel_logout_router)
    app.include_router(forgot_password_router)
       
    return app


app = create_app()

