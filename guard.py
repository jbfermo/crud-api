from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from supabase_auth.errors import AuthApiError, AuthSessionMissingError

from supabase_client import new_client

# auto_error=False lets us send our own 401 message
bearer = HTTPBearer(auto_error=False)


def require_user(credentials: HTTPAuthorizationCredentials | None = Depends(bearer)):
    if credentials is None:
        raise HTTPException(401, "Access token required")

    token = credentials.credentials
    try:
        response = new_client().auth.get_user(token)
    except (AuthApiError, AuthSessionMissingError):
        raise HTTPException(401, "Invalid or expired token")
    if response is None or response.user is None:
        raise HTTPException(401, "Invalid or expired token")

    return {"user": response.user, "token": token}