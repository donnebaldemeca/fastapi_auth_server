from fastapi import APIRouter

router = APIRouter(tags=["ODIC"], prefix="/.well-known")

@router.get("/openid-configuration")
async def openid_configuration():
    return {"route": "openid-configuration"}

@router.get("/jwks")
@router.get("/jwks.json")
async def jwks_json():
    return {"route": "jwks"}

@router.get("/oauth-authorization-server")
async def oauth_authorization_server():
    return {"route": "oauth-authorization-server"}

@router.get("/webfinger")
async def webfinger():
    return {"route": "webfinger"}

@router.get("/security.txt")
async def security_txt():
    return {"route": "security.txt"}