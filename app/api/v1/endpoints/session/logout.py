from fastapi import APIRouter

router = APIRouter()

@router.get("")
async def logout():
    return {"route": "logout"}

@router.post("/backchannel-logout")
async def backchannel_logout():
    return {"route": "backchannel-logout"}