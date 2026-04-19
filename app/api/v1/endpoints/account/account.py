from fastapi import APIRouter

router = APIRouter()

@router.get("")
async def account():
    return {"route": "/account"}