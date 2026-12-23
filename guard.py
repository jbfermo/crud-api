from fastapi import Header, HTTPException
from supabase_auth.errors import AuthApiError, AuthSessionMissingError

from supabase_client import new_client


def require_user(authorization: str | None = Header(default=None)):
    parts = (authorization or "").split()
    if len(parts) != 2 or parts[0].lower() != "bearer":
        raise HTTPException(401, "Access token required")

    token = parts[1]
    try:
        response = new_client().auth.get_user(token)
    except (AuthApiError, AuthSessionMissingError):  # the second covers logged-out sessions
        raise HTTPException(401, "Invalid or expired token")
    if response is None or response.user is None:
        raise HTTPException(401, "Invalid or expired token")

    return {"user": response.user, "token": token}