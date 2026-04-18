from fastapi import APIRouter

router = APIRouter(tags=["Authorization"], prefix="/api/v1/auth")

@router.post("/device-auth")
async def device_auth():
    return {"route": "device-auth"}