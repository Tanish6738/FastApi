from app.repository.user import AuthRepository
from app.core.security import (
    hash_password,
    verify_password,
    create_access_token,
    create_refresh_token
)


class AuthService:

    def __init__(self):
        self.repo = AuthRepository()

    async def register(
        self,
        email,
        username,
        password
    ):
        existing = await self.repo.get_user_by_email(
            email
        )

        if existing:
            raise ValueError(
                "Email already registered"
            )

        user = await self.repo.create_user(
            {
                "email": email,
                "username": username,
                "passwordHash": hash_password(password),
            }
        )

        return user

    async def login(
        self,
        email,
        password
    ):
        user = await self.repo.get_user_by_email(
            email
        )

        if not user:
            raise ValueError("Invalid credentials")

        if not verify_password(
            password,
            user.passwordHash
        ):
            raise ValueError("Invalid credentials")

        return {
            "access_token": create_access_token(
                user.id
            ),
            "refresh_token": create_refresh_token(
                user.id
            ),
        }
        
    async def logout(self):
        # In a real application, you would handle token invalidation here
        return {"message": "Logged out successfully"}