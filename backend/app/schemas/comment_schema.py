from pydantic import BaseModel, Field

class CommentCreate(BaseModel):
    content: str = Field(
        ..., 
        min_length=1,
        max_length=1000
    )

    task_id: int = Field(..., ge=1)

    user_id: int = Field(..., ge=1) #NOT RECOMMENDED TO WRITE


class CommentUpdate(BaseModel):
    content: str = Field(
        ..., 
        min_length=1,
        max_length=1000
    )

class CommentPatch(BaseModel):
    content: str | None = Field(
        default=None,
        min_length=1,
        max_length=1000
    )

class CommentResponse(BaseModel):
    id: int 
    content : str 
    task_id: int 
    user_id : int 