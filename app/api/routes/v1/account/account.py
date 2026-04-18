from fastapi import APIRouter

router = APIRouter(tags=["Account"], prefix="/api/v1/account")

@router.post("/")
async def account():
    return {"route": "account"}