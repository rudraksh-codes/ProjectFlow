from fastapi import APIRouter

router = APIRouter(
    prefix="/attachments",
    tags=["Attachments"]
)

@router.get("/")
def get_attachments():

    return{
        "message": "Attachments endpoint"
    }

