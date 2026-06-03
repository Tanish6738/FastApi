from fastapi import APIRouter, HTTPException

from app.model.auth import (
    RegisterRequest,
    LoginRequest
)

from app.services.auth import AuthService

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

service = AuthService()


@router.post("/register")
async def register(
    payload: RegisterRequest
):
    try:
        user = await service.register(
            payload.email,
            payload.username,
            payload.password
        )

        return {
            "id": user.id,
            "email": user.email
        }

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@router.post("/login")
async def login(
    payload: LoginRequest
):
    try:
        return await service.login(
            payload.email,
            payload.password
        )

    except ValueError as e:
        raise HTTPException(
            status_code=401,
            detail=str(e)
        )
        
@router.post("/logout")
async def logout():
    try:
        await service.logout()
        return {"message": "Logged out successfully"}

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )