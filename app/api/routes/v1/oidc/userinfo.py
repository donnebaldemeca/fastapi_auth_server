from fastapi import APIRouter

router = APIRouter(tags=["OIDC"], prefix="/api/v1/oidc")

@router.post("/userinfo")
async def userinfo():
    return {"route": "userinfo"}