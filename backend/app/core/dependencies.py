from fastapi import Depends, HTTPException
from app.db.database import get_db

def get_current_user(
        db = Depends(get_db)
):
    """
    loading the authenticated user 
    using database dependency.

    - read and decode JWT
    - Query Database and find user
    - Return SQLAlchemy User model
    """

    print ("loading current user")

    return {
        "id": 1,
        "email": "john@example.com",
        "is_active": True
    }

def get_current_active_user(
        current_user = Depends(
            get_current_user
        )
):
    """
    Ensures the authenticated user is marked as active.

    this is the dependency of user authorization
    """
    if not current_user["is_active"]:
        raise HTTPException(
            status_code=403,
            detail="Inactive User"
        )
    
    return current_user 


#Fastapi doesen't cache responses, db outputs/queries, redis outputs 
#it just caches the dependency response in a single request called Dependency Caching

def get_admin_check(
        current_user = Depends(
            get_current_user, 
            use_cache=True
        )
):
    print("Checking admin permissions...")

    return True

#Dependency caching matters where there are multiple dependencies in a single endpoint depending on same core sub-dependency here get_current_user()
#it is used to save the expensive computation like jwt decode , db query, ,etc...

#We may also turn it off via "use_cache=False" in case where it is explicitly required according to code logic For Eg: a rapidly changing data, or a database need to be freshly looked up each time. 
