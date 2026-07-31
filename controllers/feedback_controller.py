from dao.feedback_dao import FeedbackDAO


class FeedbackController:
    """
    Handles all feedback related operations.
    """

    def __init__(self):
        """
        Initializes FeedbackDAO object.
        """

        self.feedback_dao = FeedbackDAO()



    # =========================
    # FEEDBACK CREATION
    # =========================

    def add_feedback(self, feedback):
        """
        Adds new feedback.
        """

        return self.feedback_dao.add_feedback(
            feedback
        )



    # =========================
    # RETRIEVE FEEDBACK
    # =========================

    def get_feedback_by_id(self, feedback_id):
        """
        Returns feedback by ID.
        """

        return self.feedback_dao.get_feedback_by_id(
            feedback_id
        )



    def get_feedback_by_complaint(self, complaint_id):
        """
        Returns feedback for a complaint.
        """

        return self.feedback_dao.get_feedback_by_complaint(
            complaint_id
        )



    def get_customer_feedback(self, customer_id):
        """
        Returns feedback submitted by customer.
        """

        return self.feedback_dao.get_feedback_by_customer(
            customer_id
        )



    def get_all_feedback(self):
        """
        Returns all feedback.
        """

        return self.feedback_dao.get_all_feedback()



    # =========================
    # UPDATE / DELETE
    # =========================

    def update_feedback(self, feedback):
        """
        Updates feedback.
        """

        return self.feedback_dao.update_feedback(
            feedback
        )



    def delete_feedback(self, feedback_id):
        """
        Deletes feedback.
        """

        return self.feedback_dao.delete_feedback(
            feedback_id
        )



    # =========================
    # STATISTICS
    # =========================

    def get_feedback_statistics(self):
        """
        Returns feedback statistics.
        """

        return {
            "average_rating": self.feedback_dao.get_average_rating(),
            "total_feedback": self.feedback_dao.get_total_feedback()
        }