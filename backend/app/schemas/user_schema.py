from pydantic import BaseModel, Field, EmailStr

class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(
        ..., 
        min_length=8, 
        max_length=50
    )
    full_name: str = Field(
        ...,
        min_length=3,
        max_length=100
    )

#change profile information 
class UserUpdate(BaseModel): 
    email: EmailStr
    full_name: str = Field(
        ...,
        min_length=3,
        max_length=100
    )

class UserPatch(BaseModel):
    email: EmailStr | None = None 
    full_name: str | None = Field(
        default=None,
        min_length=3,
        max_length=100
    )


class UserResponse(BaseModel):
    id: int 
    email: EmailStr
    full_name: str 

class UserSummary(BaseModel):
    id : int 
    full_name : str 


class UserChangePassword(BaseModel):
    current_password: str = Field(
        ...,
        min_length=8,
        max_length=50
    )
    new_password: str = Field(
        ...,
        min_length=8,
        max_length=50
    )
    confirm_password: str = Field(
        ...,
        min_length=8,
        max_length=50
    )