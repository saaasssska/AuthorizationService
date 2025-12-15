from fastapi import Depends, APIRouter, HTTPException, status
from AuthorizationService.app.models.user import UserCreate, UserResponse
from AuthorizationService.app.routers.deps import get_user_service
from AuthorizationService.app.services.user import UserService

router = APIRouter(prefix="/users", tags=["users"])

@router.post(
    "/",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new user"
)
async def create_user(
    user_data: UserCreate,
    service: UserService = Depends(get_user_service)
):
    try:
        return await service.create(user_data)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get(
    "/{user_id}",
    response_model=UserResponse,
    summary="Get user by ID"
)
async def get_user(
    user_id: int,
    service: UserService = Depends(get_user_service)
):
    user = await service.get_user_by_chat_id(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user
