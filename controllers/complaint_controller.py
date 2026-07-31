from dao.complaint_dao import ComplaintDAO
from dao.category_dao import CategoryDAO


class ComplaintController:
    """
    Handles common complaint related operations.
    """

    def __init__(self):
        """
        Initializes DAO objects.
        """

        self.complaint_dao = ComplaintDAO()
        self.category_dao = CategoryDAO()



    # =========================
    # COMPLAINT CREATION
    # =========================

    def create_complaint(self, complaint):
        """
        Creates a new complaint.
        """

        return self.complaint_dao.add_complaint(
            complaint
        )



    # =========================
    # SEARCH OPERATIONS
    # =========================

    def get_complaint_by_id(self, complaint_id):
        """
        Returns complaint by ID.
        """

        return self.complaint_dao.get_complaint_by_id(
            complaint_id
        )



    def get_complaint_by_number(self, complaint_number):
        """
        Returns complaint by complaint number.
        """

        return self.complaint_dao.get_complaint_by_number(
            complaint_number
        )



    # =========================
    # FILTER OPERATIONS
    # =========================

    def get_complaints_by_status(self, status):
        """
        Returns complaints by status.
        """

        return self.complaint_dao.get_complaints_by_status(
            status
        )



    def get_complaints_by_priority(self, priority):
        """
        Returns complaints by priority.
        """

        return self.complaint_dao.get_complaints_by_priority(
            priority
        )



    def get_complaints_by_category(self, category_id):
        """
        Returns complaints by category.
        """

        return self.complaint_dao.get_complaints_by_category(
            category_id
        )



    # =========================
    # GENERAL OPERATIONS
    # =========================

    def get_all_complaints(self):
        """
        Returns all complaints.
        """

        return self.complaint_dao.get_all_complaints()



    def update_complaint(self, complaint):
        """
        Updates complaint details.
        """

        return self.complaint_dao.update_complaint(
            complaint
        )



    def delete_complaint(self, complaint_id):
        """
        Deletes complaint.
        """

        return self.complaint_dao.delete_complaint(
            complaint_id
        )



    # =========================
    # CATEGORY SUPPORT
    # =========================

    def get_all_categories(self):
        """
        Returns all complaint categories.
        """

        return self.category_dao.get_all_categories()