import tkinter as tk
from tkinter import ttk, messagebox

from config.settings import AppSettings
from controllers.customer_controller import CustomerController


class MyComplaintsView:
    """
    Shows a customer their own past complaints, including each
    complaint's number -- which is what they need to look up its
    status later.
    """

    def __init__(self, root, user):

        self.root = root
        self.user = user

        self.controller = CustomerController()

        self.frame = tk.Frame(
            self.root,
            bg=AppSettings.BACKGROUND_COLOR
        )

        self.frame.pack(
            expand=True,
            fill="both"
        )

        self.create_widgets()

        self.load_complaints()



    def create_widgets(self):
        """
        Creates the past-complaints screen widgets.
        """

        title = tk.Label(
            self.frame,
            text="My Complaints",
            font=AppSettings.TITLE_FONT,
            bg=AppSettings.BACKGROUND_COLOR,
            fg=AppSettings.TEXT_COLOR
        )

        title.pack(pady=15)


        table_frame = tk.Frame(
            self.frame,
            bg=AppSettings.BACKGROUND_COLOR
        )

        table_frame.pack(
            expand=True,
            fill="both",
            padx=20,
            pady=10
        )

        columns = (
            "number",
            "title",
            "status",
            "created_at"
        )

        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=AppSettings.TREEVIEW_HEIGHT
        )

        for column, text, width in (
            ("number", "Complaint Number", 170),
            ("title", "Title", 300),
            ("status", "Status", 140),
            ("created_at", "Submitted On", 180),
        ):
            self.tree.heading(column, text=text)
            self.tree.column(column, width=width)

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.tree.yview
        )

        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", expand=True, fill="both")
        scrollbar.pack(side="right", fill="y")


        hint = tk.Label(
            self.frame,
            text=(
                "Tip: copy a Complaint Number from here and paste it "
                "into \"Complaint Status\" to track it."
            ),
            font=AppSettings.NORMAL_FONT,
            bg=AppSettings.BACKGROUND_COLOR,
            fg=AppSettings.TEXT_COLOR
        )

        hint.pack(pady=(5, 10))


        button_row = tk.Frame(
            self.frame,
            bg=AppSettings.BACKGROUND_COLOR
        )

        button_row.pack(pady=10)

        refresh_button = tk.Button(
            button_row,
            text="Refresh",
            font=AppSettings.BUTTON_FONT,
            bg=AppSettings.BUTTON_COLOR,
            command=self.load_complaints
        )

        refresh_button.grid(row=0, column=0, padx=5)

        back_button = tk.Button(
            button_row,
            text="Back",
            font=AppSettings.BUTTON_FONT,
            command=self.back
        )

        back_button.grid(row=0, column=1, padx=5)



    def load_complaints(self):
        """
        Loads this customer's complaints into the table.
        """

        for row in self.tree.get_children():
            self.tree.delete(row)

        complaints = self.controller.get_my_complaints(
            self.user.user_id
        )

        if not complaints:

            self.tree.insert(
                "",
                tk.END,
                values=("No complaints filed yet.", "", "", "")
            )

            return

        for complaint in complaints:

            self.tree.insert(
                "",
                tk.END,
                values=(
                    complaint.complaint_number,
                    complaint.title,
                    complaint.status,
                    complaint.created_at
                )
            )



    def back(self):
        """
        Returns to the customer dashboard.
        """

        self.frame.destroy()

        from views.dashboard_view import DashboardView

        DashboardView(
            self.root,
            self.user
        )