from pydantic import BaseModel, Field

#metadata only (not the actual file)
class AttachmentCreate(BaseModel):
    filename: str = Field(
        ..., 
        min_length=1,
        max_length=100
    )
    task_id: int = Field(
        ...,
        ge=1
    )

class AttachmentUpdate(AttachmentCreate):
    pass

class AttachmentPatch(BaseModel):
    filename: str | None = Field(
        default=None,
        min_length=1,
        max_length=100
    )
    task_id: int | None = Field(
        default=None,
        ge=1
    )

class AttachmentResponse(BaseModel):
    id: int 
    filename: str 
    task_id: int 