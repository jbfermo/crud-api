from fastapi import APIRouter, Header
from fastapi.responses import JSONResponse

router = APIRouter()


@router.get("/public/info")
def public_info():
    return {"message": "Welcome stranger! This info is public."}


@router.get("/protected/profile")
def profile(authorization: str | None = Header(default=None)):
    parts = (authorization or "").split()
    if len(parts) != 2 or parts[0].lower() != "bearer":
        return JSONResponse(status_code=401, content={"error": "Access token required"})

    token = parts[1]  # not verified yet; that's Stage 3
    return {"message": "Token received"}