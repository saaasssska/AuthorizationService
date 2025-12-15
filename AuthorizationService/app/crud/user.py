from typing import Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio.session import AsyncSession
from AuthorizationService.app.models.user import UserORM

class UserRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_chat_id(self, chat_id: int) -> Optional[UserORM]:
        result = await self.session.execute(
            select(UserORM).where(UserORM.chat_id == chat_id)
        )
        return result.scalar_one_or_none()

    async def create(self, user_data) -> UserORM:
        db_user = UserORM(
            chat_id=user_data.chat_id,
            name=user_data.name,
            username=user_data.username,
            is_deleted=False
        )
        self.session.add(db_user)
        await self.session.commit()
        await self.session.refresh(db_user)
        return db_user
