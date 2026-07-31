from dao.user_dao import UserDAO
from utils.validation import Validation


class LoginController:
    """
    Handles user authentication and role-based navigation.
    """

    def __init__(self):
        self.user_dao = UserDAO()

    def login(self, email, password):

        if Validation.is_empty(email):
            return {
                "success": False,
                "message": "Email cannot be empty"
            }

        if Validation.is_empty(password):
            return {
                "success": False,
                "message": "Password cannot be empty"
            }

        user = self.user_dao.login(email, password)

        if user is None:
            return {
                "success": False,
                "message": "Invalid email or password"
            }

        return {
            "success": True,
            "message": "Login successful",
            "user": user
        }

    def get_dashboard(self, user):

        role = user.role.strip().lower()

        print("Role from database:", role)

        if role == "admin":
            return "admin"

        elif role == "customer":
            return "customer"

        elif role == "employee":
            return "employee"

        return None