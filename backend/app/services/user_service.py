from app.repositories.user_repository import UserRepository
from fastapi import HTTPException

class UserService:
    def __init__(self):
        self.repository = UserRepository() 

    def get_users(self):
        return self.repository.get_all()
    
    def get_user(self, user_id: int):
        user = self.repository.get_by_id(user_id)

        if user is None : 
            raise HTTPException(
                status_code=404,
                detail="User not found"
            )
        
        return user
    
    def create_user(self, user_data):
        return self.repository.create(user_data.model_dump())
    
    def update_user(self, user_id: int, user_data):
        user = self.repository.update(
            user_id,
            user_data.model_dump()
        )
        if user is None:
            raise HTTPException(
                status_code=404,
                detail="User not found"
            )
        
        return user
    
    def patch_user(self, user_id: int, user_data):
        user = self.repository.patch(
            user_id, 
            user_data.model_dump(exclude_unset=True)
        )
        
        if user is None:
            raise HTTPException(
                status_code=404,
                detail="User not found"
            )
        
        return user
    
    
    def delete_user(self, user_id: int):
        deleted = self.repository.delete(user_id)
        if not deleted:
            raise HTTPException(
                status_code=404,
                detail="User not found"
            )

    