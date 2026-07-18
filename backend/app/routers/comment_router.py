from fastapi import APIRouter, status, Path, Depends
from typing import List

from app.services.comment_service import CommentService
from app.schemas.comment_schema import (
    CommentCreate,
    CommentUpdate,
    CommentResponse,
    CommentPatch
)
from app.core.dependencies import get_current_active_user

router = APIRouter(
    prefix="/comments",
    tags=["Comment"]
)

service = CommentService()


@router.get(
    "/",
    response_model=List[CommentResponse],
    status_code=status.HTTP_200_OK
)
async def get_comments(
    current_user=Depends(get_current_active_user)
):
    return service.get_comments()


@router.get(
    "/{comment_id}",
    response_model=CommentResponse,
    status_code=status.HTTP_200_OK
)
async def get_comment(
    comment_id: int = Path(
        ...,
        ge=1,
        description="Comment ID"
    ),
    current_user=Depends(get_current_active_user)
):
    return service.get_comment(comment_id)


@router.post(
    "/",
    response_model=CommentResponse,
    status_code=status.HTTP_201_CREATED
)
async def create_comment(
    comment_data: CommentCreate,
    current_user=Depends(get_current_active_user)
):
    return service.create_comment(comment_data)


@router.put(
    "/{comment_id}",
    response_model=CommentResponse,
    status_code=status.HTTP_200_OK
)
async def update_comment(
    comment_data: CommentUpdate,
    comment_id: int = Path(
        ...,
        ge=1,
        description="Comment ID"
    ),
    current_user=Depends(get_current_active_user)
):
    return service.update_comment(comment_id, comment_data)


@router.patch(
    "/{comment_id}",
    response_model=CommentResponse,
    status_code=status.HTTP_200_OK
)
async def patch_comment(
    comment_data: CommentPatch,
    comment_id: int = Path(
        ...,
        ge=1,
        description="Comment ID"
    ),
    current_user=Depends(get_current_active_user)
):
    return service.patch_comment(comment_id, comment_data)


@router.delete(
    "/{comment_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
async def delete_comment(
    comment_id: int = Path(
        ...,
        ge=1,
        description="Comment ID"
    ),
    current_user=Depends(get_current_active_user)
):
    service.delete_comment(comment_id)