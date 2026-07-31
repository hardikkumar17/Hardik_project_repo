from datetime import datetime

from config.constants import Role


class User:
    """
    Represents a user of the Complaint Management System.
    """

    def __init__(
            self,
            user_id=None,
            full_name="",
            email="",
            password="",
            phone="",
            role=Role.CUSTOMER,
            created_at=None
    ):

        self.user_id = user_id

        self.full_name = full_name

        self.email = email

        self.password = password

        self.phone = phone

        self.role = role

        self.created_at = (
            created_at
            if created_at
            else datetime.now()
        )


    def __str__(self):
        """
        Returns readable string representation.
        """

        return (
            f"User("
            f"id={self.user_id}, "
            f"name='{self.full_name}', "
            f"email='{self.email}', "
            f"role='{self.role}')"
        )