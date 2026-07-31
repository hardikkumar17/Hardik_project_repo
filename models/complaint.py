from config.constants import Status, Priority


class Complaint:
    """
    Represents a complaint registered by a customer.
    """

    def __init__(
        self,
        complaint_id=None,
        complaint_number="",
        customer_id=None,
        category_id=None,
        assigned_employee_id=None,
        title="",
        description="",
        location="",
        image_path="",
        status=Status.SUBMITTED,
        priority=Priority.MEDIUM,
        created_at=None,
        updated_at=None
    ):
        self.complaint_id = complaint_id
        self.complaint_number = complaint_number
        self.customer_id = customer_id
        self.category_id = category_id
        self.assigned_employee_id = assigned_employee_id
        self.title = title
        self.description = description
        self.location = location
        self.image_path = image_path
        self.status = status
        self.priority = priority
        self.created_at = created_at
        self.updated_at = updated_at

    def __str__(self):
        return (
            f"Complaint("
            f"ID={self.complaint_id}, "
            f"Number='{self.complaint_number}', "
            f"Customer ID={self.customer_id}, "
            f"Category ID={self.category_id}, "
            f"Assigned Employee ID={self.assigned_employee_id}, "
            f"Title='{self.title}', "
            f"Description='{self.description}', "
            f"Location='{self.location}', "
            f"Image='{self.image_path}', "
            f"Status='{self.status}', "
            f"Priority='{self.priority}', "
            f"Created At='{self.created_at}', "
            f"Updated At='{self.updated_at}')"
        )