from fastapi import APIRouter

router = APIRouter()

@router.get("")
async def user_info():
    return {"route": "/user-info"}