from http.client import HTTPException

from fastapi import Depends, APIRouter
from pywin.dialogs import status

from AuthorizationService.app.models.user import User
from AuthorizationService.app.routers.deps import get_user_service
from AuthorizationService.app.services.user import UserService

router = APIRouter(prefix="/users", tags=["users"])

@router.post(
    "/",
    response_model=User,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new user"
)
async def create_user(
    user_data: User,
    service: UserService = Depends(get_user_service)
):
    try:
        return await service.create(user_data)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

@router.get(
    "/{user_id}",
    response_model=User,
    summary="Get user by ID"
)
async def get_user(
    user_id: int,
    service: UserService = Depends(get_user_service)
):
    user = await service.get_user_by_chat_id(user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return user