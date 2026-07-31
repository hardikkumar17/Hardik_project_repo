from models.user import User
from config.constants import Role


class Employee(User):
    """
    Represents an employee user.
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
        Initializes Employee object.
        """

        super().__init__(
            user_id=user_id,
            full_name=full_name,
            email=email,
            password=password,
            phone=phone,
            role=Role.EMPLOYEE,
            created_at=created_at
        )


    def __str__(self):
        """
        Returns readable string representation of Employee object.
        """

        return (
            f"Employee("
            f"id={self.user_id}, "
            f"name='{self.full_name}', "
            f"email='{self.email}', "
            f"role='{self.role}')"
        )