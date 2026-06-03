from prisma.models import User
from app.core.database import database


class AuthRepository:

    async def get_user_by_email(
        self,
        email: str
    ):
        return await database.client.user.find_unique(
            where={"email": email}
        )

    async def create_user(
        self,
        data: dict
    ):
        return await database.client.user.create(
            data=data
        )