from dao.complaint_dao import ComplaintDAO
from dao.complaint_history_dao import ComplaintHistoryDAO


class EmployeeController:
    """
    Handles all employee related operations.
    """

    def __init__(self):
        """
        Initializes DAO objects.
        """

        self.complaint_dao = ComplaintDAO()
        self.history_dao = ComplaintHistoryDAO()



    # =========================
    # COMPLAINT MANAGEMENT
    # =========================

    def get_assigned_complaints(self, employee_id):
        """
        Returns complaints assigned to employee.
        """

        return self.complaint_dao.get_complaints_by_employee(
            employee_id
        )



    def get_complaint_details(self, complaint_id):
        """
        Returns complaint details.
        """

        return self.complaint_dao.get_complaint_by_id(
            complaint_id
        )



    def update_complaint_status(
        self,
        complaint_id,
        status,
        updated_at
    ):
        """
        Updates complaint status.
        """

        return self.complaint_dao.update_status(
            complaint_id,
            status,
            updated_at
        )



    def update_complaint(self, complaint):
        """
        Updates complaint details.
        """

        return self.complaint_dao.update_complaint(
            complaint
        )



    # =========================
    # COMPLAINT HISTORY
    # =========================

    def add_complaint_history(self, history):
        """
        Adds complaint status history.
        """

        return self.history_dao.add_history(
            history
        )



    def get_complaint_history(self, complaint_id):
        """
        Returns complaint history.
        """

        return self.history_dao.get_history_by_complaint(
            complaint_id
        )