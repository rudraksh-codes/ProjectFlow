from fastapi import APIRouter, Body

router = APIRouter(
    prefix="/auth",
    tags = ["Authentication"]
)

@router.post("/login")
def login(credentials = Body(description="hidden credintials body")):

    """
    jwt auth will be implemented 
    """

    return {
        "message": "Login endpoint"
    }

@router.post("/register")
def register():
    return {
        "message" "Register endpoint"
    }