from fastapi import APIRouter

router = APIRouter(tags=["Recovery"], prefix="/api/v1/recovery")

@router.post("/forgot-password")
async def forgot_password():
    return {"route": "forgot-password"}