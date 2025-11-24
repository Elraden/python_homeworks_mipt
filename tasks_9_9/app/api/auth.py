from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime

from app.database.config import get_session
from app.repositories.user_repository import UserRepository
from app.schemas.user import UserRegister, UserLogin
from app.schemas.token import Token, RefreshTokenRequest, AccessTokenResponse
from app.services.auth import hash_password, verify_password
from app.services.token import (
    generate_access_token,
    generate_refresh_token,
    access_expiry,
    refresh_expiry
)
from app.api.deps import active_access_tokens
from app.models.user import User


router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/register")
async def register(data: UserRegister, session: AsyncSession = Depends(get_session)):
    repo = UserRepository(session)

    if await repo.get_by_username(data.username):
        raise HTTPException(400, "Пользователь уже существует")

    user = User(
        username=data.username,
        password_hash=hash_password(data.password)
    )

    await repo.create(user)
    return user


@router.post("/login", response_model=Token)
async def login(data: UserLogin, session: AsyncSession = Depends(get_session)):
    repo = UserRepository(session)
    user = await repo.get_by_username(data.username)

    if not user or not verify_password(data.password, user.password_hash):
        raise HTTPException(401, "Неверные данные")

    access = generate_access_token()
    refresh = generate_refresh_token()

    user.refresh_token = refresh
    user.refresh_expire = refresh_expiry()
    await repo.save(user)

    active_access_tokens[access] = access_expiry()

    return Token(
        access_token=access,
        refresh_token=refresh
    )


@router.post("/refresh", response_model=AccessTokenResponse)
async def refresh(data: RefreshTokenRequest, session: AsyncSession = Depends(get_session)):
    repo = UserRepository(session)
    user = await repo.get_by_refresh(data.refresh_token)

    if not user:
        raise HTTPException(401, "Неверный refresh_token")

    if user.refresh_expire < datetime.utcnow():
        raise HTTPException(401, "Refresh token истёк")

    new_access = generate_access_token()
    active_access_tokens[new_access] = access_expiry()

    return AccessTokenResponse(access_token=new_access)


@router.post("/logout")
async def logout(data: RefreshTokenRequest, session: AsyncSession = Depends(get_session)):
    repo = UserRepository(session)
    user = await repo.get_by_refresh(data.refresh_token)

    if not user:
        raise HTTPException(401, "Неверный refresh_token")

    user.refresh_token = None
    user.refresh_expire = None
    await repo.save(user)

    return {"message": "Вы успешно вышли"}
