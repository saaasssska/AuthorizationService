from fastapi import Depends
from AuthorizationService.app.crud.user import UserRepository
from AuthorizationService.app.services.user import UserService

def get_user_repository() -> UserRepository:
    # В реальном проекте используйте dependency injection для сессии
    from sqlalchemy.ext.asyncio import AsyncSession
    from AuthorizationService.app.core.database import async_session_maker
    session = async_session_maker()
    return UserRepository(session)

def get_user_service(
    repo: UserRepository = Depends(get_user_repository)
) -> UserService:
    return UserService(repo)
