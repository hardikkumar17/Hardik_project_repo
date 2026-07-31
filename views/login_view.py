import tkinter as tk
from tkinter import messagebox

from controllers.login_controller import LoginController
from config.settings import AppSettings


class LoginView:
    """
    Handles user login interface.
    """

    def __init__(self, root):

        self.root = root

        self.controller = LoginController()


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
        Creates login screen widgets.
        """


        title = tk.Label(
            self.frame,
            text="Login",
            font=AppSettings.TITLE_FONT,
            bg=AppSettings.BACKGROUND_COLOR,
            fg="#000000"
        )

        title.pack(
            pady=20
        )



        # =========================
        # EMAIL
        # =========================

        email_label = tk.Label(
            self.frame,
            text="Email",
            font=AppSettings.NORMAL_FONT,
            bg=AppSettings.BACKGROUND_COLOR,
            fg="#000000"
        )

        email_label.pack()



        self.email_entry = tk.Entry(
            self.frame,
            font=AppSettings.NORMAL_FONT,
            width=AppSettings.ENTRY_WIDTH,
            bg="white",
            fg="black",
            insertbackground="black"
        )

        self.email_entry.pack(
            pady=5
        )



        # =========================
        # PASSWORD
        # =========================

        password_label = tk.Label(
            self.frame,
            text="Password",
            font=AppSettings.NORMAL_FONT,
            bg=AppSettings.BACKGROUND_COLOR,
            fg="#000000"
        )

        password_label.pack()



        self.password_entry = tk.Entry(
            self.frame,
            font=AppSettings.NORMAL_FONT,
            width=AppSettings.ENTRY_WIDTH,
            show="*",
            bg="white",
            fg="black",
            insertbackground="black"
        )

        self.password_entry.pack(
            pady=5
        )



        # =========================
        # LOGIN BUTTON
        # =========================

        login_button = tk.Button(
            self.frame,
            text="Login",
            font=AppSettings.BUTTON_FONT,
            bg="#494848",
            fg="#000000",
            command=self.login
        )

        login_button.pack(
            pady=20
        )



        # =========================
        # REGISTER BUTTON
        # =========================

        register_button = tk.Button(
            self.frame,
            text="Register",
            font=AppSettings.BUTTON_FONT,
            bg="#494848",
            fg="#000000",
            command=self.open_register
        )

        register_button.pack(
            pady=10
        )



    def login(self):
        """
        Handles login button click.
        """


        email = self.email_entry.get()

        password = self.password_entry.get()



        result = self.controller.login(
            email,
            password
        )



        if result["success"]:

            user = result["user"]


            messagebox.showinfo(
                "Success",
                result["message"]
            )


            dashboard = self.controller.get_dashboard(
                user
            )


            self.open_dashboard(
                dashboard,
                user
            )



        else:

            messagebox.showerror(
                "Login Failed",
                result["message"]
            )



    def open_register(self):
        """
        Opens registration screen.
        """


        self.frame.destroy()


        from views.register_view import RegisterView


        RegisterView(
            self.root
        )



    def open_dashboard(self, dashboard, user):
        """
        Opens dashboard according to user role.
        """


        self.frame.destroy()



        if dashboard == "admin":

            from views.admin_view import AdminView


            AdminView(
                self.root,
                user
            )



        elif dashboard == "customer":

            from views.dashboard_view import DashboardView


            DashboardView(
                self.root,
                user
            )



        elif dashboard == "employee":

            from views.employee_view import EmployeeView


            EmployeeView(
                self.root,
                user
            )



        else:

            messagebox.showerror(
                "Error",
                "Unknown user role"
            )




