from fastapi import APIRouter

router = APIRouter(tags=["Account"], prefix="/api/v1/account")

@router.post("/register")
async def register():
    return {"route": "register"}