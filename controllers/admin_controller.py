from datetime import datetime

from dao.user_dao import UserDAO
from dao.complaint_dao import ComplaintDAO
from dao.category_dao import CategoryDAO


class AdminController:
    """
    Handles all admin related operations.
    """

    def __init__(self):
        """
        Initializes DAO objects.
        """

        self.user_dao = UserDAO()
        self.complaint_dao = ComplaintDAO()
        self.category_dao = CategoryDAO()



    # =========================
    # USER MANAGEMENT
    # =========================

    def add_employee(self, employee):
        """
        Adds a new employee.
        """

        return self.user_dao.add_user(employee)



    def get_all_users(self):
        """
        Returns all users.
        """

        return self.user_dao.get_all_users()



    def get_all_employees(self):
        """
        Returns all employees.
        """

        return self.user_dao.get_users_by_role(
            "employee"
        )



    # def get_employee_list(self):
    #     """
    #     Returns all employees.
    #     """

    #     return self.user_dao.get_users_by_role(
    #         "employee"
    #     )



    def delete_user(self, user_id):
        """
        Deletes a user.
        """

        return self.user_dao.delete_user(
            user_id
        )



    # =========================
    # COMPLAINT MANAGEMENT
    # =========================


    def get_all_complaints(self):
        """
        Returns all complaints with
        customer, category and employee details.
        """

        return self.complaint_dao.get_all_complaints_with_details()



    def get_complaint_by_id(self, complaint_id):
        """
        Returns a single complaint by ID, including its
        image_path -- used to open the attached photo.
        """

        return self.complaint_dao.get_complaint_by_id(
            complaint_id
        )



    def search_complaint(self, keyword):
        """
        Searches complaints using keyword.
        """

        return self.complaint_dao.search_complaints(
            keyword
        )



    def get_complaints_by_status(self, status):
        """
        Returns complaints based on status.
        """

        return self.complaint_dao.get_complaints_by_status(
            status
        )



    def assign_complaint(self, complaint_id, employee_id):
        """
        Assigns complaint to an employee.
        """

        updated_at = datetime.now()

        return self.complaint_dao.assign_employee(
            complaint_id,
            employee_id,
            updated_at
        )



    def update_complaint_status(self, complaint_id, status):
        """
        Updates complaint status.
        """

        updated_at = datetime.now()

        return self.complaint_dao.update_status(
            complaint_id,
            status,
            updated_at
        )



    def delete_complaint(self, complaint_id):
        """
        Deletes a complaint.
        """

        return self.complaint_dao.delete_complaint(
            complaint_id
        )



    # =========================
    # CATEGORY MANAGEMENT
    # =========================


    def add_category(self, category):
        """
        Adds a complaint category.
        """

        return self.category_dao.add_category(
            category
        )



    def get_all_categories(self):
        """
        Returns all complaint categories.
        """

        return self.category_dao.get_all_categories()



    def update_category(self, category):
        """
        Updates a complaint category.
        """

        return self.category_dao.update_category(
            category
        )



    def delete_category(self, category_id):
        """
        Deletes a complaint category.
        """

        if self.category_dao.is_category_in_use(
            category_id
        ):
            return False


        return self.category_dao.delete_category(
            category_id
        )



    # =========================
    # DASHBOARD STATISTICS
    # =========================


    def get_dashboard_data(self):
        """
        Returns admin dashboard statistics.
        """

        return {
            "total_users":
                self.user_dao.get_total_users(),

            "total_complaints":
                self.complaint_dao.get_total_complaints(),

            "total_categories":
                self.category_dao.get_total_categories()
        }