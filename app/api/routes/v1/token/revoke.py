from fastapi import APIRouter

router = APIRouter(tags=["Token"], prefix="/api/v1/token")

@router.post("/revoke")
async def revoke():
    return {"route": "revoke"}