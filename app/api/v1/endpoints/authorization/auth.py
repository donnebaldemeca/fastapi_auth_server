from fastapi import APIRouter

router = APIRouter()

@router.get("")
async def auth():
    return {"route": "/auth"}