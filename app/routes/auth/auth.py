from fastapi import APIRouter, Depends, HTTPException, status

from app.db.database import get_db
from app.schemes.auth import UserCreate, UserLogin, Token
from app.services.auth.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["auth"])


def get_auth_service(db=Depends(get_db)):
    return AuthService(db)


@router.post("/register", response_model=dict)
async def register(
    user: UserCreate,
    service: AuthService = Depends(get_auth_service)
):
    """
    Register a new user.
    """
    db_user = await service.register_user(
        username=user.username,
        email=user.email,
        password=user.password
    )
    return {
        "id": db_user.id,
        "username": db_user.username,
        "email": db_user.email,
        "created_at": db_user.created_at
    }


@router.post("/login", response_model=Token)
async def login(
    user: UserLogin,
    service: AuthService = Depends(get_auth_service)
):
    """
    Authenticate user and return access token.
    """
    return await service.login(user.username, user.password)
