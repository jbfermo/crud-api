from fastapi import APIRouter
from fastapi.responses import JSONResponse
from supabase_auth.errors import AuthApiError, AuthWeakPasswordError

from supabase_client import new_client
from fastapi import Depends, Response
from guard import require_user

router = APIRouter(prefix="/auth", tags=["auth"])


def error(status, message):
    return JSONResponse(status_code=status, content={"error": message})


def read_credentials(body):
    email = body.get("email")
    password = body.get("password")
    if not isinstance(email, str) or not email.strip():
        return None
    if not isinstance(password, str) or not password:
        return None
    return {"email": email.strip(), "password": password}


@router.post("/signup", status_code=201)
def signup(body: dict):
    credentials = read_credentials(body)
    if credentials is None:
        return error(400, "Email and password are required")
    try:
        response = new_client().auth.sign_up(credentials)
    except (AuthApiError, AuthWeakPasswordError) as exc:
        return error(400, exc.message)
    return response.user


@router.post("/login")
def login(body: dict):
    credentials = read_credentials(body)
    if credentials is None:
        return error(400, "Email and password are required")
    try:
        response = new_client().auth.sign_in_with_password(credentials)
    except AuthApiError:
        return error(401, "Invalid login credentials")
    return {
        "access_token": response.session.access_token,
        "refresh_token": response.session.refresh_token,
    }

@router.post("/logout", status_code=204)
def logout(auth=Depends(require_user)):
    new_client().auth.admin.sign_out(auth["token"], "local")
    return Response(status_code=204)