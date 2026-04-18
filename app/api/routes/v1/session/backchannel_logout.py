from fastapi import APIRouter

router = APIRouter(tags=["Session"], prefix="/api/v1/session")

@router.post("/backchannel-logout")
async def backchannel_logout():
    return {"route": "backchannel-logout"}