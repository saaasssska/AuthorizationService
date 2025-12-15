from typing import Optional
from AuthorizationService.app.models.user import UserORM, UserResponse, UserCreate
from AuthorizationService.app.crud.user import UserRepository

class UserService:
    def __init__(self, repo: UserRepository):
        self.repo = repo

    async def get_user_by_chat_id(self, chat_id: int) -> Optional[UserResponse]:
        user = await self.repo.get_by_chat_id(chat_id)
        return UserResponse.model_validate(user) if user else None

    async def create(self, user_data: UserCreate) -> UserResponse:
        user = await self.repo.create(user_data)
        return UserResponse.model_validate(user)
