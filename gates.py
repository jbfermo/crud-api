from fastapi import APIRouter, Header
from fastapi.responses import JSONResponse
from supabase_auth.errors import AuthApiError

from supabase_client import new_client

router = APIRouter()


@router.get("/public/info")
def public_info():
    return {"message": "Welcome stranger! This info is public."}


@router.get("/protected/profile")
def profile(authorization: str | None = Header(default=None)):
    parts = (authorization or "").split()
    if len(parts) != 2 or parts[0].lower() != "bearer":
        return JSONResponse(status_code=401, content={"error": "Access token required"})

    token = parts[1]
    invalid = JSONResponse(status_code=401, content={"error": "Invalid or expired token"})
    try:
        response = new_client().auth.get_user(token)
    except AuthApiError:
        return invalid
    if response is None or response.user is None:
        return invalid

    user = response.user
    return {"id": user.id, "email": user.email, "created_at": user.created_at}