from fastapi import APIRouter

from app.api.v1.endpoints.account.account import router as account_router_v1
from app.api.v1.endpoints.account.register import router as register_router_v1
from app.api.v1.endpoints.authorization.auth import router as auth_router_v1
from app.api.v1.endpoints.authorization.device_auth import router as device_auth_router_v1
from app.api.v1.endpoints.oidc.user_info import router as oidc_user_info_router_v1
from app.api.v1.endpoints.oidc.well_known import router as oidc_well_known_router_v1
from app.api.v1.endpoints.recovery.forgot_password import router as forgot_password_router_v1
from app.api.v1.endpoints.session.logout import router as logout_router_v1

api_router = APIRouter()

api_router.include_router(
    account_router_v1,
    prefix="/account",
    tags=["Account"]
)

api_router.include_router(
    register_router_v1,
    prefix="/register",
    tags=["Account"]
)

api_router.include_router(
    auth_router_v1,
    prefix="/auth",
    tags=["Authorization"]
)

api_router.include_router(
    device_auth_router_v1,
    prefix="/device/auth",
    tags=["Authorization"]
)

api_router.include_router(
    oidc_user_info_router_v1,
    prefix="/oidc/user-info",
    tags=["OIDC"]
)

api_router.include_router(
    oidc_well_known_router_v1,
    prefix="/.well-known",
    tags=["OIDC"]
)

api_router.include_router(
    forgot_password_router_v1,
    prefix="/recovery",
    tags=["Recovery"]
)

api_router.include_router(
    logout_router_v1,
    prefix="/logout",
    tags=["Session"]
)

