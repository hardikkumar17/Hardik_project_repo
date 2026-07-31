import tkinter as tk

from config.settings import AppSettings
from controllers.admin_controller import AdminController


class AdminView:
    """
    Admin dashboard interface.
    """

    def __init__(self, root, user):

        self.root = root
        self.user = user

        self.controller = AdminController()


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
        Creates admin dashboard widgets.
        """


        title = tk.Label(
            self.frame,
            text="Admin Dashboard",
            font=AppSettings.TITLE_FONT,
            bg=AppSettings.BACKGROUND_COLOR,
            fg=AppSettings.TEXT_COLOR
        )

        title.pack(
            pady=20
        )



        welcome = tk.Label(
            self.frame,
            text=f"Welcome, {self.user.full_name}",
            font=AppSettings.HEADER_FONT,
            bg=AppSettings.BACKGROUND_COLOR,
            fg=AppSettings.TEXT_COLOR
        )

        welcome.pack(
            pady=10
        )



        self.show_statistics()



        user_button = tk.Button(
            self.frame,
            text="Manage Users",
            font=AppSettings.BUTTON_FONT,
            bg=AppSettings.BUTTON_COLOR,
            command=self.manage_users
        )

        user_button.pack(
            pady=8
        )



        complaint_button = tk.Button(
            self.frame,
            text="Manage Complaints",
            font=AppSettings.BUTTON_FONT,
            bg=AppSettings.BUTTON_COLOR,
            command=self.manage_complaints
        )

        complaint_button.pack(
            pady=8
        )



        category_button = tk.Button(
            self.frame,
            text="Manage Categories",
            font=AppSettings.BUTTON_FONT,
            bg=AppSettings.BUTTON_COLOR,
            command=self.manage_categories
        )

        category_button.pack(
            pady=8
        )



        report_button = tk.Button(
            self.frame,
            text="Reports",
            font=AppSettings.BUTTON_FONT,
            bg=AppSettings.BUTTON_COLOR,
            command=self.open_reports
        )

        report_button.pack(
            pady=8
        )



        change_password_button = tk.Button(
            self.frame,
            text="Change Password",
            font=AppSettings.BUTTON_FONT,
            bg=AppSettings.BUTTON_COLOR,
            command=self.open_change_password
        )

        change_password_button.pack(
            pady=8
        )



        logout_button = tk.Button(
            self.frame,
            text="Logout",
            font=AppSettings.BUTTON_FONT,
            bg=AppSettings.ERROR_COLOR,
            command=self.logout
        )

        logout_button.pack(
            pady=15
        )



    def open_change_password(self):
        """
        Opens the change password dialog.
        """

        from views.change_password_view import ChangePasswordDialog

        ChangePasswordDialog(
            self.root,
            self.user
        )



    def show_statistics(self):
        """
        Displays admin dashboard statistics.
        """

        data = self.controller.get_dashboard_data()


        statistics = (
            f"Total Users : {data['total_users']}\n"
            f"Total Complaints : {data['total_complaints']}\n"
            f"Total Categories : {data['total_categories']}"
        )


        label = tk.Label(
            self.frame,
            text=statistics,
            font=AppSettings.NORMAL_FONT,
            bg=AppSettings.BACKGROUND_COLOR,
            fg="#000000"
        )

        label.pack(
            pady=15
        )



    def manage_users(self):
        """
        Opens user management screen.
        """

        self.frame.destroy()


        from views.user_view import UserView

        UserView(
            self.root,
            self.user
        )



    def manage_complaints(self):
        """
        Opens complaint management screen.
        """

        self.frame.destroy()


        from views.manage_complaints_view import ManageComplaintsView

        ManageComplaintsView(
            self.root,
            self.user
        )



    def manage_categories(self):
        """
        Opens category management screen.
        """

        self.frame.destroy()


        from views.category_view import CategoryView

        CategoryView(
            self.root,
            self.user
        )



    def open_reports(self):
        """
        Opens report screen.
        """

        self.frame.destroy()


        from views.report_view import ReportView

        ReportView(
            self.root,
            self.user
        )



    def logout(self):
        """
        Logs out admin and returns to login.
        """

        self.frame.destroy()


        from views.login_view import LoginView

        LoginView(
            self.root
        )


