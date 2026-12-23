from fastapi import APIRouter, Depends

from guard import require_user

router = APIRouter()


@router.get("/public/info")
def public_info():
    return {"message": "Welcome stranger! This info is public."}


@router.get("/protected/profile")
def profile(auth=Depends(require_user)):
    user = auth["user"]
    return {"id": user.id, "email": user.email, "created_at": user.created_at}


@router.get("/protected/dashboard")
def dashboard(auth=Depends(require_user)):
    return {"message": f"Welcome to your dashboard, {auth['user'].email}"}