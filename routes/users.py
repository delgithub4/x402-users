from fastapi import APIRouter

from services.user_service import UserService

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

service = UserService()


@router.get("/")
def users():

    return service.list_users()
