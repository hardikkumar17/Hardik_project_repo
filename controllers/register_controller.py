from dao.user_dao import UserDAO
from models.user import User
from utils.validation import Validation
from utils.password import hash_password
from config.constants import Role


class RegisterController:
    """
    Handles user registration operations.
    """

    def __init__(self):
        """
        Initializes UserDAO object.
        """

        self.user_dao = UserDAO()



    def register(
        self,
        full_name,
        email,
        password,
        phone
    ):
        """
        Registers a new customer.
        """

        # =========================
        # VALIDATION
        # =========================

        if Validation.is_empty(full_name):

            return {
                "success": False,
                "message": "Name cannot be empty"
            }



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



        if Validation.is_empty(phone):

            return {
                "success": False,
                "message": "Phone cannot be empty"
            }



        if not Validation.is_valid_email(email):

            return {
                "success": False,
                "message": "Invalid email format"
            }



        if not Validation.is_valid_phone(phone):

            return {
                "success": False,
                "message": "Invalid phone number"
            }



        if not Validation.is_valid_password(password):

            return {
                "success": False,
                "message": (
                    "Password must be at least 8 characters and include "
                    "an uppercase letter, a lowercase letter, a digit "
                    "and a special character (@$!%*?&)"
                )
            }



        # =========================
        # CHECK DUPLICATE EMAIL
        # =========================

        existing_user = (
            self.user_dao.get_user_by_email(email)
        )


        if existing_user is not None:

            return {
                "success": False,
                "message": "Email already registered"
            }



        # =========================
        # CREATE USER OBJECT
        # =========================

        user = User(

            full_name=full_name,

            email=email,

            password=hash_password(password),

            phone=phone,

            role=Role.CUSTOMER

        )



        # =========================
        # SAVE USER
        # =========================

        result = self.user_dao.add_user(
            user
        )



        if result:

            return {
                "success": True,
                "message": "Registration successful"
            }



        return {
            "success": False,
            "message": "Registration failed"
        }