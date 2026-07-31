import tkinter as tk
from tkinter import messagebox

from config.settings import AppSettings
from config.constants import Status
from controllers.complaint_controller import ComplaintController


class StatusView:
    """
    Handles complaint status checking interface.
    """

    def __init__(self, root, user):

        self.root = root
        self.user = user

        self.controller = ComplaintController()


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
        Creates status view widgets.
        """


        title = tk.Label(
            self.frame,
            text="Complaint Status",
            font=AppSettings.TITLE_FONT,
            bg=AppSettings.BACKGROUND_COLOR,
            fg=AppSettings.TEXT_COLOR
        )

        title.pack(
            pady=20
        )



        label = tk.Label(
            self.frame,
            text="Enter Complaint Number",
            font=AppSettings.NORMAL_FONT,
            bg=AppSettings.BACKGROUND_COLOR,
            fg=AppSettings.TEXT_COLOR
        )

        label.pack()



        self.complaint_entry = tk.Entry(
            self.frame,
            font=AppSettings.NORMAL_FONT,
            width=35
        )

        self.complaint_entry.pack(
            pady=10
        )



        search_button = tk.Button(
            self.frame,
            text="Search",
            font=AppSettings.BUTTON_FONT,
            bg=AppSettings.BUTTON_COLOR,
            command=self.search_complaint
        )

        search_button.pack(
            pady=10
        )



        self.result_label = tk.Label(
            self.frame,
            text="",
            font=AppSettings.NORMAL_FONT,
            bg=AppSettings.BACKGROUND_COLOR,
            fg=AppSettings.TEXT_COLOR,
            justify="left"
        )

        self.result_label.pack(
            pady=20
        )



        back_button = tk.Button(
            self.frame,
            text="Back",
            font=AppSettings.BUTTON_FONT,
            command=self.back
        )

        back_button.pack()



    def search_complaint(self):
        """
        Searches complaint by complaint number.
        """


        complaint_number = (
            self.complaint_entry.get()
            .strip()
        )


        if complaint_number == "":

            messagebox.showerror(
                "Error",
                "Please enter complaint number"
            )

            return



        complaint = (
            self.controller
            .get_complaint_by_number(
                complaint_number
            )
        )



        if complaint is None:

            messagebox.showerror(
                "Not Found",
                "Complaint not found"
            )

            return



        if complaint.customer_id != self.user.user_id:

            messagebox.showerror(
                "Error",
                "You cannot view this complaint"
            )

            return

        is_resolved = complaint.status in (
            Status.RESOLVED,
            Status.CLOSED,
        )
 
        resolved_text = (
            "Yes"
            if is_resolved
            else "No"
        )

        details = (
            f"Complaint Number : {complaint.complaint_number}\n\n"
            f"Title : {complaint.title}\n"
            f"Description : {complaint.description}\n"
            f"Status : {complaint.status}\n"
            f"Resolved : {resolved_text}\n"
            f"Location : {complaint.location}\n"
            f"Created At : {complaint.created_at}"
        )


        self.result_label.config(
            text=details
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