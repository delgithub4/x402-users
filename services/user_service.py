from repositories.user_repository import UserRepository


class UserService:

    def __init__(self):

        self.repository = UserRepository()

    def list_users(self):

        return {

            "users": self.repository.all()

        }
