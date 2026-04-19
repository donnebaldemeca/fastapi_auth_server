from fastapi import APIRouter

router = APIRouter()

@router.get("")
async def device_auth():
    return {"route": "/device/auth"}