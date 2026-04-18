from fastapi import APIRouter

router = APIRouter(tags=["Token"], prefix="/api/v1/token")

@router.post("/introspect")
async def introspect():
    return {"route": "introspect"}