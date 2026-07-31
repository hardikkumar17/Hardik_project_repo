import tkinter as tk
from tkinter import messagebox

from config.settings import AppSettings
from controllers.register_controller import RegisterController


class RegisterView:
    """
    Handles new user registration screen.
    """

    def __init__(self, root):

        self.root = root

        self.controller = RegisterController()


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
        Creates registration form widgets.
        """


        title = tk.Label(
            self.frame,
            text="Create Account",
            font=AppSettings.TITLE_FONT,
            bg=AppSettings.BACKGROUND_COLOR,
            fg="#000000"
        )

        title.pack(
            pady=20
        )



        fields = [
            ("Full Name", "name_entry"),
            ("Email", "email_entry"),
            ("Password", "password_entry"),
            ("Phone", "phone_entry")
        ]


        for label_text, attribute in fields:

            label = tk.Label(
                self.frame,
                text=label_text,
                font=AppSettings.NORMAL_FONT,
                bg=AppSettings.BACKGROUND_COLOR,
                fg="#000000"
            )

            label.pack()


            entry = tk.Entry(
                self.frame,
                font=AppSettings.NORMAL_FONT,
                width=35,
                fg="#080808",
                bg="#EEE9E9"
            )


            if attribute == "password_entry":

                entry.config(
                    show="*"
                )


            entry.pack(
                pady=5
            )


            setattr(
                self,
                attribute,
                entry
            )



        register_button = tk.Button(
            self.frame,
            text="Register",
            font=AppSettings.BUTTON_FONT,
            bg=AppSettings.BUTTON_COLOR,
            command=self.register
        )

        register_button.pack(
            pady=15
        )



        back_button = tk.Button(
            self.frame,
            text="Back to Login",
            font=AppSettings.BUTTON_FONT,
            command=self.back
        )

        back_button.pack()



    def register(self):
        """
        Sends registration data to controller.
        """


        name = self.name_entry.get().strip()

        email = self.email_entry.get().strip()

        password = self.password_entry.get().strip()

        phone = self.phone_entry.get().strip()



        if (
            name == ""
            or email == ""
            or password == ""
            or phone == ""
        ):

            messagebox.showerror(
                "Error",
                "All fields are required"
            )

            return



        result = self.controller.register(

            name,

            email,

            password,

            phone

        )



        if result["success"]:

            messagebox.showinfo(
                "Success",
                result["message"]
            )

            self.back()


        else:

            messagebox.showerror(
                "Error",
                result["message"]
            )



    def back(self):
        """
        Returns to login screen.
        """

        self.frame.destroy()


        from views.login_view import LoginView


        LoginView(
            self.root
        )


