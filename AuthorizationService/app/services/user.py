from typing import Optional

from AuthorizationService.app.crud.user import UserRepository
from AuthorizationService.app.models.user import User


class UserService:
    def __init__(self, user_repo: UserRepository):
        self.user_repo = user_repo

    async def create(self, user_data: User) -> User:
        existing = await self.user_repo.get_by_chat_id(user_data.chat_id)
        if existing:
            raise ValueError("User with this chat_id already exists")

        user_dict = user_data.model_dump(by_alias=False)
        db_user = await self.user_repo.create(user_dict)
        return User.model_validate(db_user)

    async def get_user_by_chat_id(self, user_id: int) -> Optional[User]:
        db_user = await self.user_repo.get_by_chat_id(user_id)
        if not db_user:
            return None
        return User.model_validate(db_user)
