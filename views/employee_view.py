import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

from config.settings import AppSettings
from config.constants import Status
from controllers.employee_controller import EmployeeController
from models.complaint_history import ComplaintHistory


class EmployeeView:
    """
    Employee dashboard interface.
    """

    def __init__(self, root, user):

        self.root = root
        self.user = user

        self.controller = EmployeeController()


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
        Creates employee dashboard widgets.
        """

        title = tk.Label(
            self.frame,
            text="Employee Dashboard",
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



        self.complaint_label = tk.Label(
            self.frame,
            text="",
            font=AppSettings.NORMAL_FONT,
            bg=AppSettings.BACKGROUND_COLOR
        )

        self.complaint_label.pack(
            pady=10
        )



        view_button = tk.Button(
            self.frame,
            text="View Assigned Complaints",
            font=AppSettings.BUTTON_FONT,
            bg=AppSettings.BUTTON_COLOR,
            command=self.show_complaints
        )

        view_button.pack(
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


        self.load_statistics()



    def open_change_password(self):
        """
        Opens the change password dialog.
        """

        from views.change_password_view import ChangePasswordDialog

        ChangePasswordDialog(
            self.root,
            self.user
        )



    def load_statistics(self):
        """
        Loads employee complaint statistics.
        """

        complaints = (
            self.controller
            .get_assigned_complaints(
                self.user.user_id
            )
        )


        self.complaint_label.config(
            text=f"Assigned Complaints : {len(complaints)}"
        )



    def show_complaints(self):
        """
        Displays assigned complaints.
        """

        complaints = (
            self.controller
            .get_assigned_complaints(
                self.user.user_id
            )
        )


        window = tk.Toplevel(
            self.root
        )


        window.title(
            "Assigned Complaints"
        )


        window.geometry(
            "700x400"
        )


        self.complaints_window = window

        table = ttk.Treeview(
            window,
            columns=(
                "id",
                "title",
                "status",
                "priority"
            ),
            show="headings"
        )

        self.assigned_table = table


        table.heading(
            "id",
            text="ID"
        )


        table.heading(
            "title",
            text="Title"
        )


        table.heading(
            "status",
            text="Status"
        )


        table.heading(
            "priority",
            text="Priority"
        )


        table.column(
            "id",
            width=50
        )


        table.column(
            "title",
            width=250
        )


        table.column(
            "status",
            width=120
        )


        table.column(
            "priority",
            width=120
        )


        table.pack(
            expand=True,
            fill="both"
        )


        for complaint in complaints:

            table.insert(
                "",
                tk.END,
                values=(
                    complaint.complaint_id,
                    complaint.title,
                    complaint.status,
                    complaint.priority
                )
            )


        update_button = tk.Button(
            window,
            text="Update Status",
            font=AppSettings.BUTTON_FONT,
            bg=AppSettings.BUTTON_COLOR,
            command=self.open_update_status_dialog
        )

        update_button.pack(pady=8)



    def open_update_status_dialog(self):
        """
        Opens a dialog letting the employee change the status of the
        complaint currently selected in the assigned-complaints table.
        """

        selected = self.assigned_table.selection()

        if not selected:
            messagebox.showerror("Error", "Select a complaint first")
            return

        values = self.assigned_table.item(selected[0], "values")
        complaint_id = int(values[0])
        current_status = values[2]

        dialog = tk.Toplevel(self.complaints_window)
        dialog.title(f"Update Status - Complaint #{complaint_id}")
        dialog.geometry("350x220")

        tk.Label(
            dialog,
            text="New Status",
            font=AppSettings.NORMAL_FONT
        ).pack(pady=(15, 5))

        status_var = tk.StringVar(value=current_status)

        status_dropdown = ttk.Combobox(
            dialog,
            textvariable=status_var,
            values=Status.ALL,
            state="readonly",
            width=25
        )

        status_dropdown.pack(pady=5)

        tk.Label(
            dialog,
            text="Remarks",
            font=AppSettings.NORMAL_FONT
        ).pack(pady=(10, 5))

        remarks_entry = tk.Entry(dialog, width=35)
        remarks_entry.pack(pady=5)

        def save_status():

            new_status = status_var.get()
            remarks = remarks_entry.get().strip()
            updated_at = datetime.now()

            result = self.controller.update_complaint_status(
                complaint_id,
                new_status,
                updated_at
            )

            if not result:
                messagebox.showerror("Error", "Could not update status")
                return

            history = ComplaintHistory(
                complaint_id=complaint_id,
                status=new_status,
                remarks=remarks,
                updated_by=self.user.user_id,
                updated_at=updated_at
            )

            self.controller.add_complaint_history(history)

            messagebox.showinfo("Success", "Complaint status updated")

            dialog.destroy()
            self.complaints_window.destroy()
            self.show_complaints()
            self.load_statistics()

        save_button = tk.Button(
            dialog,
            text="Save",
            font=AppSettings.BUTTON_FONT,
            bg=AppSettings.BUTTON_COLOR,
            command=save_status
        )

        save_button.pack(pady=15)



    def logout(self):
        """
        Returns to login screen.
        """

        self.frame.destroy()


        from views.login_view import LoginView


        LoginView(
            self.root
        )