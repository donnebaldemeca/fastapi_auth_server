from fastapi import APIRouter

router = APIRouter()

@router.get("/")
async def token():
    return {"route": "/token"}

@router.get("/introspect")
async def introspect():
    return {"route": "/introspect"}

@router.get("/revoke")
async def revoke():
    return {"route": "/revoke"}