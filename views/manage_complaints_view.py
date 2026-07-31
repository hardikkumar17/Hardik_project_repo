import os
import subprocess
import sys

import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from tkinter import simpledialog

from controllers.admin_controller import AdminController
from config.settings import AppSettings
from config.constants import Status


class ManageComplaintsView:
    """
    Admin screen used to manage all complaints.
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
            fill="both",
            expand=True
        )

        # ==========================
        # Variables
        # ==========================

        self.search_var = tk.StringVar()

        self.status_var = tk.StringVar()

        self.status_var.set("All")

        # ==========================
        # Create UI
        # ==========================

        self.create_widgets()

        self.load_complaints()


    # ======================================================
    # UI
    # ======================================================

    def create_widgets(self):

        # --------------------------
        # Heading
        # --------------------------

        title = tk.Label(

            self.frame,

            text="Manage Complaints",

            font=AppSettings.TITLE_FONT,

            bg=AppSettings.BACKGROUND_COLOR,

            fg=AppSettings.TEXT_COLOR

        )

        title.pack(
            pady=15
        )


        # --------------------------
        # Top Controls
        # --------------------------

        top_frame = tk.Frame(

            self.frame,

            bg=AppSettings.BACKGROUND_COLOR

        )

        top_frame.pack(

            fill="x",

            padx=20,

            pady=10

        )


        # Search Label

        tk.Label(

            top_frame,

            text="Search",

            font=AppSettings.NORMAL_FONT,

            bg=AppSettings.BACKGROUND_COLOR

        ).grid(

            row=0,

            column=0,

            padx=5

        )


        self.search_entry = tk.Entry(

            top_frame,

            textvariable=self.search_var,

            font=AppSettings.NORMAL_FONT,

            width=30

        )

        self.search_entry.grid(

            row=0,

            column=1,

            padx=5

        )


        search_button = tk.Button(

            top_frame,

            text="Search",

            font=AppSettings.BUTTON_FONT,

            bg=AppSettings.BUTTON_COLOR,

            command=self.search_complaints

        )

        search_button.grid(

            row=0,

            column=2,

            padx=10

        )


        # --------------------------
        # Status Filter
        # --------------------------

        tk.Label(

            top_frame,

            text="Status",

            font=AppSettings.NORMAL_FONT,

            bg=AppSettings.BACKGROUND_COLOR

        ).grid(

            row=0,

            column=3,

            padx=(30, 5)

        )


        self.status_combo = ttk.Combobox(

            top_frame,

            textvariable=self.status_var,

            width=18,

            state="readonly"

        )

        self.status_combo["values"] = ("All",) + Status.ALL

        self.status_combo.grid(

            row=0,

            column=4,

            padx=5

        )

        self.status_combo.bind(

            "<<ComboboxSelected>>",

            lambda event: self.filter_complaints()

        )


        refresh_button = tk.Button(

            top_frame,

            text="Refresh",

            font=AppSettings.BUTTON_FONT,

            bg=AppSettings.BUTTON_COLOR,

            command=self.refresh

        )

        refresh_button.grid(

            row=0,

            column=5,

            padx=20

        )


        # ===================================================
        # Treeview Frame
        # ===================================================

        self.table_frame = tk.Frame(

            self.frame,

            bg=AppSettings.BACKGROUND_COLOR

        )

        self.table_frame.pack(

            fill="both",

            expand=True,

            padx=20,

            pady=10

        )

        self.create_table()

        # ===================================================
        # Bottom Buttons
        # ===================================================

        button_frame = tk.Frame(

            self.frame,

            bg=AppSettings.BACKGROUND_COLOR

        )

        button_frame.pack(

            pady=15

        )


        tk.Button(

            button_frame,

            text="View Details",

            font=AppSettings.BUTTON_FONT,

            width=15,

            command=self.view_details

        ).grid(

            row=0,

            column=0,

            padx=5

        )


        tk.Button(

            button_frame,

            text="View Image",

            font=AppSettings.BUTTON_FONT,

            width=15,

            command=self.view_image

        ).grid(

            row=0,

            column=1,

            padx=5

        )


        tk.Button(

            button_frame,

            text="Assign Employee",

            font=AppSettings.BUTTON_FONT,

            width=18,

            command=self.assign_employee

        ).grid(

            row=0,

            column=2,

            padx=5

        )


        tk.Button(

            button_frame,

            text="Update Status",

            font=AppSettings.BUTTON_FONT,

            width=15,

            command=self.update_status

        ).grid(

            row=0,

            column=3,

            padx=5

        )


        tk.Button(

            button_frame,

            text="Delete",

            font=AppSettings.BUTTON_FONT,

            width=12,

            command=self.delete_complaint

        ).grid(

            row=0,

            column=4,

            padx=5

        )


        tk.Button(

            button_frame,

            text="Back",

            font=AppSettings.BUTTON_FONT,

            width=12,

            command=self.back

        ).grid(

            row=0,

            column=5,

            padx=5

        )

    # ======================================================
    # Complaint Table
    # ======================================================

    def create_table(self):
        """
        Creates complaint table.
        """

        columns = (

            "ID",

            "Complaint No",

            "Customer",

            "Category",

            "Title",

            "Priority",

            "Status",

            "Employee",

            "Created"

        )


        self.tree = ttk.Treeview(

            self.table_frame,

            columns=columns,

            show="headings",

            height=18

        )


        for column in columns:

            self.tree.heading(

                column,

                text=column

            )


        self.tree.column(

            "ID",

            width=60,

            anchor="center"

        )

        self.tree.column(

            "Complaint No",

            width=180,

            anchor="center"

        )

        self.tree.column(

            "Customer",

            width=180

        )

        self.tree.column(

            "Category",

            width=140

        )

        self.tree.column(

            "Title",

            width=220

        )

        self.tree.column(

            "Priority",

            width=100,

            anchor="center"

        )

        self.tree.column(

            "Status",

            width=120,

            anchor="center"

        )

        self.tree.column(

            "Employee",

            width=180

        )

        self.tree.column(

            "Created",

            width=150,

            anchor="center"

        )


        vertical_scroll = ttk.Scrollbar(

            self.table_frame,

            orient="vertical",

            command=self.tree.yview

        )

        horizontal_scroll = ttk.Scrollbar(

            self.table_frame,

            orient="horizontal",

            command=self.tree.xview

        )


        self.tree.configure(

            yscrollcommand=vertical_scroll.set,

            xscrollcommand=horizontal_scroll.set

        )


        self.tree.pack(

            side="left",

            fill="both",

            expand=True

        )


        vertical_scroll.pack(

            side="right",

            fill="y"

        )


        horizontal_scroll.pack(

            side="bottom",

            fill="x"

        )


    # ======================================================
    # Load Complaints
    # ======================================================

    def load_complaints(self):
        """
        Loads all complaints into the table.
        """

        if not hasattr(self, "tree"):

            self.create_table()


        for item in self.tree.get_children():

            self.tree.delete(item)


        complaints = self.controller.get_all_complaints()


        for complaint in complaints:

            self.tree.insert(

                "",

                tk.END,

                values=complaint

            )



    def refresh_table(self):
        """
        Refresh complaint list.
        """

        self.load_complaints()

    def refresh(self):
        """
        Refreshes complaint table.
        """

        self.search_var.set("")

        self.status_var.set("All")

        self.load_complaints()

    def get_selected_complaint(self):
        """
        Returns selected complaint from table.
        """

        selected = self.tree.selection()


        if not selected:
            messagebox.showwarning(
                "Warning",
                "Please select a complaint first."
            )

            return None


        values = self.tree.item(
            selected[0]
        )["values"]


        return values

    
    def search_complaints(self):
        """
        Searches complaint using complaint number
        or customer id.
        """

        keyword = self.search_entry.get()


        complaints = self.controller.search_complaint(
            keyword
        )


        self.display_complaints(
            complaints
        )



    def filter_complaints(self):
        """
        Filters complaints according to status.
        """

        status = self.status_combo.get()


        if status == "All":

            complaints = self.controller.get_all_complaints()

        else:

            complaints = self.controller.get_complaints_by_status(
                status
            )


        self.display_complaints(
            complaints
        )



    def display_complaints(self, complaints):
        """
        Displays complaints in Treeview.
        """

        for row in self.tree.get_children():
            self.tree.delete(row)


        for complaint in complaints:

            self.tree.insert(
                "",
                "end",
                values=complaint
            )

    

    def assign_employee(self):
        """
        Assigns complaint to employee.
        """

        complaint = self.get_selected_complaint()


        if complaint is None:
            return


        employee_id = simpledialog.askinteger(
            "Assign Employee",
            "Enter Employee ID:"
        )


        if employee_id is None:
            return


        complaint_id = complaint[0]


        result = self.controller.assign_complaint(
            complaint_id,
            employee_id
        )


        if result:

            messagebox.showinfo(
                "Success",
                "Complaint assigned successfully."
            )

            self.refresh_table()

        else:

            messagebox.showerror(
                "Error",
                "Unable to assign complaint."
            )

    def view_details(self):
        """
        Shows selected complaint details.
        """

        complaint = self.get_selected_complaint()


        if complaint is None:
            return


        details = f"""
Complaint ID:
{complaint[0]}

Complaint Number:
{complaint[1]}

Customer:
{complaint[2]}

Category:
{complaint[3]}

Title:
{complaint[4]}

Priority:
{complaint[5]}

Status:
{complaint[6]}

Employee:
{complaint[7]}

Created:
{complaint[8]}
"""


        messagebox.showinfo(
            "Complaint Details",
            details
        )

    def view_image(self):
        """
        Opens the photo attached to the selected complaint
        using the system's default image viewer.
        """

        row = self.get_selected_complaint()

        if row is None:
            return


        complaint_id = row[0]

        complaint = self.controller.get_complaint_by_id(
            complaint_id
        )


        if complaint is None:

            messagebox.showerror(
                "Error",
                "Complaint not found."
            )

            return


        if not complaint.image_path:

            messagebox.showinfo(
                "No Image",
                "No image was attached to this complaint."
            )

            return


        if not os.path.exists(complaint.image_path):

            messagebox.showerror(
                "Error",
                "The attached image file could not be "
                "found on disk."
            )

            return


        try:

            if sys.platform.startswith("darwin"):
                subprocess.call(["open", complaint.image_path])

            elif sys.platform.startswith("win"):
                os.startfile(complaint.image_path)

            else:
                subprocess.call(["xdg-open", complaint.image_path])

        except OSError as e:

            print("Open Image Error:", e)

            messagebox.showerror(
                "Error",
                "Unable to open the image file."
            )

    def update_status(self):
        """
        Updates complaint status.
        """

        complaint = self.get_selected_complaint()


        if complaint is None:
            return


        complaint_id = complaint[0]
        current_status = complaint[6]

        dialog = tk.Toplevel(self.frame)
        dialog.title(f"Update Status - Complaint #{complaint_id}")
        dialog.geometry("320x160")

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

        def save_status():

            new_status = status_var.get()

            result = self.controller.update_complaint_status(
                complaint_id,
                new_status
            )

            dialog.destroy()

            if result:

                messagebox.showinfo(
                    "Success",
                    "Status updated successfully."
                )

                self.refresh_table()

            else:

                messagebox.showerror(
                    "Error",
                    "Status update failed."
                )

        save_button = tk.Button(
            dialog,
            text="Save",
            font=AppSettings.BUTTON_FONT,
            bg=AppSettings.BUTTON_COLOR,
            command=save_status
        )

        save_button.pack(pady=15)

    def delete_complaint(self):
        """
        Deletes selected complaint.
        """

        complaint = self.get_selected_complaint()


        if complaint is None:
            return


        complaint_id = complaint[0]


        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this complaint?"
        )


        if not confirm:
            return


        result = self.controller.delete_complaint(
            complaint_id
        )


        if result:

            messagebox.showinfo(
                "Success",
                "Complaint deleted successfully."
            )

            self.refresh_table()


        else:

            messagebox.showerror(
                "Error",
                "Unable to delete complaint."
            )

    def back(self):
        """
        Goes back from complaint management screen.
        """

        self.frame.destroy()

        from views.admin_view import AdminView

        AdminView(
            self.root,
            self.user
        )