from fastapi import APIRouter

router = APIRouter(tags=["Token"], prefix="/api/v1/token")

@router.post("/")
async def token():
    return {"route": "token"}