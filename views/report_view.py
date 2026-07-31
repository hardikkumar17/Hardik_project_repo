import tkinter as tk

from config.settings import AppSettings
from controllers.report_controller import ReportController


class ReportView:
    """
    Handles admin reports and statistics.
    """

    def __init__(self, root, user):

        self.root = root
        self.user = user

        self.controller = ReportController()


        self.frame = tk.Frame(
            self.root,
            bg=AppSettings.BACKGROUND_COLOR
        )

        self.frame.pack(
            expand=True,
            fill="both"
        )


        self.create_widgets()



    def create_widgets(self):
        """
        Creates report dashboard widgets.
        """

        title = tk.Label(
            self.frame,
            text="Reports Dashboard",
            font=AppSettings.TITLE_FONT,
            bg=AppSettings.BACKGROUND_COLOR,
            fg=AppSettings.TEXT_COLOR
        )

        title.pack(
            pady=20
        )



        self.report_label = tk.Label(
            self.frame,
            text="",
            font=AppSettings.NORMAL_FONT,
            bg=AppSettings.BACKGROUND_COLOR,
            fg=AppSettings.TEXT_COLOR,
            justify="left"
        )

        self.report_label.pack(
            pady=20
        )



        refresh_button = tk.Button(
            self.frame,
            text="Refresh Reports",
            font=AppSettings.BUTTON_FONT,
            bg=AppSettings.BUTTON_COLOR,
            command=self.load_reports
        )

        refresh_button.pack(
            pady=10
        )



        back_button = tk.Button(
            self.frame,
            text="Back",
            font=AppSettings.BUTTON_FONT,
            command=self.back
        )

        back_button.pack(
            pady=10
        )


        self.load_reports()



    def load_reports(self):
        """
        Loads dashboard statistics.
        """

        data = (
            self.controller
            .get_dashboard_report()
        )


        users = data["users"]

        complaints = data["complaints"]

        feedback = data["feedback"]



        report = (

            "USER REPORT\n"
            "====================\n"
            f"Total Users : {users['total_users']}\n"
            f"Employees : {users['total_employees']}\n"
            f"Customers : {users['total_customers']}\n\n"


            "COMPLAINT REPORT\n"
            "====================\n"
            f"Total Complaints : "
            f"{complaints['total_complaints']}\n"
            f"Pending : {complaints['pending']}\n"
            f"Resolved : {complaints['resolved']}\n\n"


            "FEEDBACK REPORT\n"
            "====================\n"
            f"Total Feedback : "
            f"{feedback['total_feedback']}\n"
            f"Average Rating : "
            f"{feedback['average_rating']}"
        )


        self.report_label.config(
            text=report
        )



    def back(self):
        """
        Returns to dashboard based on user role.
        """

        self.frame.destroy()


        if self.user.role == "admin":

            from views.admin_view import AdminView

            AdminView(
                self.root,
                self.user
            )


        elif self.user.role == "employee":

            from views.employee_view import EmployeeView

            EmployeeView(
                self.root,
                self.user
            )


        else:

            from views.dashboard_view import DashboardView

            DashboardView(
                self.root,
                self.user
            )