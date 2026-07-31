from dao.user_dao import UserDAO
from dao.complaint_dao import ComplaintDAO
from dao.complaint_history_dao import ComplaintHistoryDAO
from dao.feedback_dao import FeedbackDAO


class CustomerController:
    """
    Handles all customer related operations.
    """

    def __init__(self):
        """
        Initializes DAO objects.
        """

        self.user_dao = UserDAO()
        self.complaint_dao = ComplaintDAO()
        self.history_dao = ComplaintHistoryDAO()
        self.feedback_dao = FeedbackDAO()


    # =========================
    # PROFILE MANAGEMENT
    # =========================

    def get_profile(self, user_id):
        """
        Returns customer profile.
        """

        return self.user_dao.get_user_by_id(user_id)



    def update_profile(self, user):
        """
        Updates customer profile.
        """

        return self.user_dao.update_user(user)



    # =========================
    # COMPLAINT MANAGEMENT
    # =========================

    def submit_complaint(self, complaint):
        """
        Submits a new complaint.
        """

        return self.complaint_dao.add_complaint(complaint)



    def get_my_complaints(self, customer_id):
        """
        Returns complaints submitted by customer.
        """

        return self.complaint_dao.get_complaints_by_customer(
            customer_id
        )



    def get_complaint_details(self, complaint_id):
        """
        Returns complaint details.
        """

        return self.complaint_dao.get_complaint_by_id(
            complaint_id
        )



    # =========================
    # COMPLAINT HISTORY
    # =========================

    def get_complaint_history(self, complaint_id):
        """
        Returns complaint status history.
        """

        return self.history_dao.get_history_by_complaint(
            complaint_id
        )



    # =========================
    # FEEDBACK MANAGEMENT
    # =========================

    def add_feedback(self, feedback):
        """
        Adds feedback for a complaint.
        """

        return self.feedback_dao.add_feedback(feedback)



    def get_my_feedback(self, customer_id):
        """
        Returns all feedback submitted by customer.
        """

        return self.feedback_dao.get_feedback_by_customer(
            customer_id
        )



    def update_feedback(self, feedback):
        """
        Updates customer feedback.
        """

        return self.feedback_dao.update_feedback(feedback)



    def delete_feedback(self, feedback_id):
        """
        Deletes feedback.
        """

        return self.feedback_dao.delete_feedback(
            feedback_id
        )