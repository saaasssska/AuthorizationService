from typing import Optional

from sqlalchemy import select, BigInteger, false
from sqlalchemy.ext.asyncio.session import AsyncSession

from AuthorizationService.app.models.user import User


class UserRepository:

    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_chat_id(self, chat_id: int) -> Optional[User]:
        result = await self.session.execute(
            select(User).where(User.chat_id == chat_id)
        )
        return result.scalar_one_or_none()

    async def create(self, user: User) -> User:
        db_user = User(
            chat_id=user.chat_id,
            name=user.name,
            username=user.username,
            is_deleted=false
        )
        self.session.add(db_user)
        await self.session.commit()
        await self.session.refresh(db_user)
        return db_user
