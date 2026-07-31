import tkinter as tk
from tkinter import messagebox

from config.settings import AppSettings
from controllers.password_controller import PasswordController


class ChangePasswordDialog:
    """
    Reusable "Change Password" dialog, usable from any dashboard
    (admin, employee or customer) for the currently logged-in user.

    Opens as a Toplevel on top of the given parent window, so it
    does not disturb the dashboard screen underneath it.
    """

    def __init__(self, parent, user):

        self.parent = parent
        self.user = user

        self.controller = PasswordController()

        self.window = tk.Toplevel(parent)

        self.window.title("Change Password")

        self.window.geometry("380x320")

        self.window.configure(
            bg=AppSettings.BACKGROUND_COLOR
        )

        self.window.resizable(False, False)

        self.window.transient(parent)
        self.window.grab_set()

        self.create_widgets()


    def create_widgets(self):
        """
        Creates the change-password form widgets.
        """

        title = tk.Label(
            self.window,
            text="Change Password",
            font=AppSettings.HEADER_FONT,
            bg=AppSettings.BACKGROUND_COLOR,
            fg=AppSettings.TEXT_COLOR
        )

        title.pack(pady=(20, 15))


        tk.Label(
            self.window,
            text="Current Password",
            font=AppSettings.NORMAL_FONT,
            bg=AppSettings.BACKGROUND_COLOR,
            fg=AppSettings.TEXT_COLOR
        ).pack(pady=(5, 2))

        self.old_password_entry = tk.Entry(
            self.window,
            width=AppSettings.ENTRY_WIDTH,
            show="*"
        )

        self.old_password_entry.pack(pady=2)


        tk.Label(
            self.window,
            text="New Password",
            font=AppSettings.NORMAL_FONT,
            bg=AppSettings.BACKGROUND_COLOR,
            fg=AppSettings.TEXT_COLOR
        ).pack(pady=(10, 2))

        self.new_password_entry = tk.Entry(
            self.window,
            width=AppSettings.ENTRY_WIDTH,
            show="*"
        )

        self.new_password_entry.pack(pady=2)


        tk.Label(
            self.window,
            text="Confirm New Password",
            font=AppSettings.NORMAL_FONT,
            bg=AppSettings.BACKGROUND_COLOR,
            fg=AppSettings.TEXT_COLOR
        ).pack(pady=(10, 2))

        self.confirm_password_entry = tk.Entry(
            self.window,
            width=AppSettings.ENTRY_WIDTH,
            show="*"
        )

        self.confirm_password_entry.pack(pady=2)


        save_button = tk.Button(
            self.window,
            text="Save",
            font=AppSettings.BUTTON_FONT,
            bg=AppSettings.BUTTON_COLOR,
            command=self.save_password
        )

        save_button.pack(pady=20)


    def save_password(self):
        """
        Validates and submits the password change request.
        """

        old_password = self.old_password_entry.get()
        new_password = self.new_password_entry.get()
        confirm_password = self.confirm_password_entry.get()

        result = self.controller.change_password(
            self.user,
            old_password,
            new_password,
            confirm_password
        )

        if not result["success"]:
            messagebox.showerror("Error", result["message"])
            return

        messagebox.showinfo("Success", result["message"])

        self.window.destroy()
