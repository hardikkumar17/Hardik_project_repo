from models.user import User
from config.constants import Role


class Admin(User):
    """
    Represents an admin user.
    Inherits common properties and behavior from User.
    """

    def __init__(
        self,
        user_id=None,
        full_name="",
        email="",
        password="",
        phone="",
        created_at=None
    ):
        """
        Initializes Admin object.
        """

        super().__init__(
            user_id=user_id,
            full_name=full_name,
            email=email,
            password=password,
            phone=phone,
            role=Role.ADMIN,
            created_at=created_at
        )


    def __str__(self):
        """
        Returns readable string representation of Admin object.
        """

        return (
            f"Admin("
            f"id={self.user_id}, "
            f"name='{self.full_name}', "
            f"email='{self.email}', "
            f"role='{self.role}')"
        )