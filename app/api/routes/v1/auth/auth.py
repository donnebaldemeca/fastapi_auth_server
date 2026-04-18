from fastapi import APIRouter

router = APIRouter(tags=["Authorization"], prefix="/api/v1/auth")

@router.post("/")
async def auth():
    return {"route": "auth"}