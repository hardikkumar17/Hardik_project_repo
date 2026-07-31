import tkinter as tk

from config.settings import AppSettings


class DashboardView:
    """
    Customer dashboard interface.
    """

    def __init__(self, root, user):

        self.root = root
        self.user = user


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
        Creates dashboard widgets.
        """


        title = tk.Label(
            self.frame,
            text="Customer Dashboard",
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



        complaint_button = tk.Button(
            self.frame,
            text="Submit Complaint",
            font=AppSettings.BUTTON_FONT,
            bg=AppSettings.BUTTON_COLOR,
            command=self.open_complaint
        )

        complaint_button.pack(
            pady=10
        )



        my_complaints_button = tk.Button(
            self.frame,
            text="My Complaints",
            font=AppSettings.BUTTON_FONT,
            bg=AppSettings.BUTTON_COLOR,
            command=self.open_my_complaints
        )

        my_complaints_button.pack(
            pady=10
        )



        status_button = tk.Button(
            self.frame,
            text="Complaint Status",
            font=AppSettings.BUTTON_FONT,
            bg=AppSettings.BUTTON_COLOR,
            command=self.open_status
        )

        status_button.pack(
            pady=10
        )



        feedback_button = tk.Button(
            self.frame,
            text="Feedback",
            font=AppSettings.BUTTON_FONT,
            bg=AppSettings.BUTTON_COLOR,
            command=self.open_feedback
        )

        feedback_button.pack(
            pady=10
        )



        change_password_button = tk.Button(
            self.frame,
            text="Change Password",
            font=AppSettings.BUTTON_FONT,
            bg=AppSettings.BUTTON_COLOR,
            command=self.open_change_password
        )

        change_password_button.pack(
            pady=10
        )



        logout_button = tk.Button(
            self.frame,
            text="Logout",
            font=AppSettings.BUTTON_FONT,
            bg=AppSettings.ERROR_COLOR,
            command=self.logout
        )

        logout_button.pack(
            pady=20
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



    def clear_frame(self):
        """
        Clears current screen.
        """

        self.frame.destroy()



    def open_complaint(self):
        """
        Opens complaint screen.
        """

        self.clear_frame()


        from views.complaint import ComplaintView

        ComplaintView(
            self.root,
            self.user
        )



    def open_my_complaints(self):
        """
        Opens the customer's past-complaints screen.
        """

        self.clear_frame()


        from views.my_complaints_view import MyComplaintsView

        MyComplaintsView(
            self.root,
            self.user
        )



    def open_status(self):
        """
        Opens complaint status screen.
        """

        self.clear_frame()


        from views.status_view import StatusView

        StatusView(
            self.root,
            self.user
        )



    def open_feedback(self):
        """
        Opens feedback screen.
        """

        self.clear_frame()


        from views.feedback_view import FeedbackView

        FeedbackView(
            self.root,
            self.user
        )



    def logout(self):
        """
        Returns user to login screen.
        """

        self.clear_frame()


        from views.login_view import LoginView

        LoginView(
            self.root
        )