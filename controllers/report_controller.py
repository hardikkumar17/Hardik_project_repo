from dao.user_dao import UserDAO
from dao.complaint_dao import ComplaintDAO
from dao.feedback_dao import FeedbackDAO


class ReportController:
    """
    Handles report generation and statistics.
    """

    def __init__(self):
        """
        Initializes DAO objects.
        """

        self.user_dao = UserDAO()
        self.complaint_dao = ComplaintDAO()
        self.feedback_dao = FeedbackDAO()



    # =========================
    # USER REPORTS
    # =========================

    def get_user_report(self):
        """
        Returns user statistics.
        """

        return {
            "total_users": self.user_dao.get_total_users(),
            "total_employees": len(
                self.user_dao.get_users_by_role("employee")
            ),
            "total_customers": len(
                self.user_dao.get_users_by_role("customer")
            )
        }



    # =========================
    # COMPLAINT REPORTS
    # =========================

    def get_complaint_report(self):
        """
        Returns complaint statistics.
        """

        return {
            "total_complaints":
                self.complaint_dao.get_total_complaints(),

            "pending":
                len(
                    self.complaint_dao.get_complaints_by_status(
                        "pending"
                    )
                ),

            "resolved":
                len(
                    self.complaint_dao.get_complaints_by_status(
                        "resolved"
                    )
                )
        }



    def get_complaints_by_status(self, status):
        """
        Returns complaints based on status.
        """

        return self.complaint_dao.get_complaints_by_status(
            status
        )



    # =========================
    # FEEDBACK REPORTS
    # =========================

    def get_feedback_report(self):
        """
        Returns feedback statistics.
        """

        return {
            "total_feedback":
                self.feedback_dao.get_total_feedback(),

            "average_rating":
                self.feedback_dao.get_average_rating()
        }



    # =========================
    # COMPLETE DASHBOARD REPORT
    # =========================

    def get_dashboard_report(self):
        """
        Returns complete admin dashboard report.
        """

        return {
            "users": self.get_user_report(),

            "complaints":
                self.get_complaint_report(),

            "feedback":
                self.get_feedback_report()
        }