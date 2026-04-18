from fastapi import APIRouter

router = APIRouter(tags=["Session"], prefix="/api/v1/session")

@router.post("/logout")
async def logout():
    return {"route": "logout"}