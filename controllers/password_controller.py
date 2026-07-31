from dao.user_dao import UserDAO
from utils.validation import Validation
from utils.password import hash_password, verify_password


class PasswordController:
    """
    Handles password-change operations for any logged-in user
    (admin, employee or customer). Kept separate from the
    role-specific controllers so it can be reused by every
    dashboard without changing their existing behaviour.
    """

    def __init__(self):
        self.user_dao = UserDAO()

    def change_password(
        self,
        user,
        old_password,
        new_password,
        confirm_password
    ):
        """
        Validates and updates the password for the given user.
        """

        # =========================
        # VALIDATION
        # =========================

        if Validation.is_empty(old_password):

            return {
                "success": False,
                "message": "Current password cannot be empty"
            }

        if Validation.is_empty(new_password):

            return {
                "success": False,
                "message": "New password cannot be empty"
            }

        if Validation.is_empty(confirm_password):

            return {
                "success": False,
                "message": "Confirm password cannot be empty"
            }

        # =========================
        # VERIFY CURRENT PASSWORD
        # =========================

        current_user = self.user_dao.get_user_by_id(user.user_id)

        if current_user is None:

            return {
                "success": False,
                "message": "User not found"
            }

        if not verify_password(old_password, current_user.password):

            return {
                "success": False,
                "message": "Current password is incorrect"
            }

        # =========================
        # VALIDATE NEW PASSWORD
        # =========================

        if new_password != confirm_password:

            return {
                "success": False,
                "message": "New password and confirm password do not match"
            }

        if not Validation.is_valid_password(new_password):

            return {
                "success": False,
                "message": (
                    "Password must be at least 8 characters and include "
                    "an uppercase letter, a lowercase letter, a digit "
                    "and a special character (@$!%*?&)"
                )
            }

        if verify_password(new_password, current_user.password):

            return {
                "success": False,
                "message": "New password cannot be the same as current password"
            }

        # =========================
        # SAVE NEW PASSWORD
        # =========================

        result = self.user_dao.update_password(
            user.user_id,
            hash_password(new_password)
        )

        if result:

            return {
                "success": True,
                "message": "Password changed successfully"
            }

        return {
            "success": False,
            "message": "Failed to change password"
        }
