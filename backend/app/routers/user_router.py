from fastapi import APIRouter, Path, Query, status,  Depends, Body
from app.schemas.user_schema import (
    UserResponse, 
    UserPatch, 
    UserChangePassword, 
    UserSummary, 
    UserCreate,
    UserUpdate
)
from app.services.user_service import UserService
from typing import List
from app.core.dependencies import get_current_active_user

router = APIRouter(
    prefix="/users",
    tags=["User"]
)

service = UserService()


@router.get("/me")
async def get_me(
    current_user = Depends(get_current_active_user)
):
    return current_user 



@router.get(
    "/",
    response_model=List[UserResponse],
    status_code=status.HTTP_200_OK
)
#TO BE STUDIED...(full_name dropdown ?)
async def get_users(
    name_filter: str | None = Query(
        default=None,
        alias="name",
        description="filter by name"
    ),
        current_user = Depends(get_current_active_user)

):
    users = service.get_users()

    if name_filter:
        return [
            user
            for user in users
            if user["full_name"] == name_filter
        ]
    
    return users


@router.get(
    "/{user_id}",
    response_model=UserResponse,
    status_code=status.HTTP_200_OK
)
async def get_user(
        user_id: int = Path(
            ...,
            ge=1,
            description="get user by id"
        ), 
        current_user = Depends(get_current_active_user)
):
    return service.get_user(user_id)


@router.post(
    "/",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
async def create_user(
    user_data: UserCreate = Body(
        ...,
        description="user details"
    )
):
    return service.create_user(user_data)


@router.put(
    "/{user_id}",
    response_model=UserResponse,
    status_code=status.HTTP_200_OK
)
async def update_user(
    user_id: int = Path(
        ...,
        ge=1,
        description="user_id"
    ),
    user_data: UserUpdate = Body(
        ...,
        description="updated user details"
    ),
    current_user = Depends(get_current_active_user)

):
    return service.update_user(user_id, user_data)


@router.patch(
    "/{user_id}",
    response_model=UserResponse,
    status_code=status.HTTP_200_OK
)
async def patch_user(
    user_id: int = Path(
        ...,
        ge=1,
        description="user_id"
    ),
    user_data: UserPatch = Body(
        ...,
        description="patched user details"
    ),
    current_user = Depends(get_current_active_user)

):
    return service.patch_user(user_id, user_data)


@router.delete(
    "/{user_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
async def delete_user(
    user_id: int = Path(
        ...,
        ge=1,
        description="user ID"
    ),
    current_user = Depends(get_current_active_user)

):
    service.delete_user(user_id)