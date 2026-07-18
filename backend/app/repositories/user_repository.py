users = [] #List[dict]
next_user_id = 1

class UserRepository:
    def get_all(self):
        return users
    
    def get_by_id(self, user_id: int):
        for user in users :
            if user["id"] == user_id:
                return user
            
        return None
        
    def create(self, user_data: dict):
        global next_user_id

        user = {
            "id": next_user_id,
            **user_data
        }
        
        users.append(user)

        next_user_id += 1

        return user
    
    def update(self, user_id: int, user_data: dict):
        user = self.get_by_id(user_id)

        if user is None : 
            return None
        
        user["email"] = user_data["email"]
        user["full_name"] = user_data["full_name"]

        return user
    
    def patch(self, user_id: int, user_data: dict):
        user = self.get_by_id(user_id)

        if user is None:
            return None
        
        user.update(user_data)

        return user
    
    def delete(self, user_id: int):
        user = self.get_by_id(user_id)

        if user is None :
            return False
        
        users.remove(user) 

        return True
    
