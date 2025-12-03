from AuthorizationService.app.crud.user import UserRepository
from AuthorizationService.app.services.user import UserService
from fastapi import Depends

def get_user_service(
    repo: UserRepository = Depends(get_user_repository)
) -> UserService:
    return UserService(repo)