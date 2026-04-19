from fastapi import APIRouter

router = APIRouter()

@router.get("/forgot-password")
async def forgot_password():
    return {"route": "/forgot-password"}