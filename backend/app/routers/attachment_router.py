from fastapi import APIRouter, status, Path, Depends
from typing import List

from app.services.attachment_service import AttachmentService
from app.schemas.attachment_schema import (
    AttachmentCreate,
    AttachmentUpdate,
    AttachmentResponse,
    AttachmentPatch
)
from app.core.dependencies import get_current_active_user

router = APIRouter(
    prefix="/attachments",
    tags=["Attachment"]
)

service = AttachmentService()


@router.get(
    "/",
    response_model=List[AttachmentResponse],
    status_code=status.HTTP_200_OK
)
async def get_attachments(
    current_user=Depends(get_current_active_user)
):
    return service.get_attachments()


@router.get(
    "/{attachment_id}",
    response_model=AttachmentResponse,
    status_code=status.HTTP_200_OK
)
async def get_attachment(
    attachment_id: int = Path(
        ...,
        ge=1,
        description="Attachment ID"
    ),
    current_user=Depends(get_current_active_user)
):
    return service.get_attachment(attachment_id)


@router.post(
    "/",
    response_model=AttachmentResponse,
    status_code=status.HTTP_201_CREATED
)
async def create_attachment(
    attachment_data: AttachmentCreate,
    current_user=Depends(get_current_active_user)
):
    return service.create_attachment(attachment_data)


@router.put(
    "/{attachment_id}",
    response_model=AttachmentResponse,
    status_code=status.HTTP_200_OK
)
async def update_attachment(
    attachment_data: AttachmentUpdate,
    attachment_id: int = Path(
        ...,
        ge=1,
        description="Attachment ID"
    ),
    current_user=Depends(get_current_active_user)
):
    return service.update_attachment(
        attachment_id,
        attachment_data
    )


@router.patch(
    "/{attachment_id}",
    response_model=AttachmentResponse,
    status_code=status.HTTP_200_OK
)
async def patch_attachment(
    attachment_data: AttachmentPatch,
    attachment_id: int = Path(
        ...,
        ge=1,
        description="Attachment ID"
    ),
    current_user=Depends(get_current_active_user)
):
    return service.patch_attachment(
        attachment_id,
        attachment_data
    )


@router.delete(
    "/{attachment_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
async def delete_attachment(
    attachment_id: int = Path(
        ...,
        ge=1,
        description="Attachment ID"
    ),
    current_user=Depends(get_current_active_user)
):
    service.delete_attachment(attachment_id)