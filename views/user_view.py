import tkinter as tk
from tkinter import ttk, messagebox

from config.settings import AppSettings
from controllers.admin_controller import AdminController
from models.employee import Employee
from utils.validation import Validation
from utils.password import hash_password


class UserView:
    """
    Admin user management interface.

    Lets the admin add new employees and view/delete existing
    users (admins, employees and customers).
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

        self.load_users()



    def create_widgets(self):
        """
        Creates user management widgets.
        """

        title = tk.Label(
            self.frame,
            text="Manage Users",
            font=AppSettings.TITLE_FONT,
            bg=AppSettings.BACKGROUND_COLOR,
            fg=AppSettings.TEXT_COLOR
        )

        title.pack(pady=15)


        form = tk.Frame(
            self.frame,
            bg=AppSettings.BACKGROUND_COLOR
        )

        form.pack(pady=5)


        subtitle = tk.Label(
            form,
            text="Add New Employee",
            font=AppSettings.HEADER_FONT,
            bg=AppSettings.BACKGROUND_COLOR,
            fg=AppSettings.TEXT_COLOR
        )

        subtitle.grid(row=0, column=0, columnspan=2, pady=(0, 8))


        labels = ["Full Name", "Email", "Phone", "Password"]
        self.entries = {}

        for i, label_text in enumerate(labels, start=1):

            label = tk.Label(
                form,
                text=label_text,
                font=AppSettings.NORMAL_FONT,
                bg=AppSettings.BACKGROUND_COLOR,
                fg="#000000"
            )

            label.grid(row=i, column=0, sticky="e", padx=5, pady=4)

            show = "*" if label_text == "Password" else None

            entry = tk.Entry(
                form,
                font=AppSettings.NORMAL_FONT,
                width=AppSettings.ENTRY_WIDTH,
                show=show
            )

            entry.grid(row=i, column=1, padx=5, pady=4)

            self.entries[label_text] = entry


        add_button = tk.Button(
            self.frame,
            text="Add Employee",
            font=AppSettings.BUTTON_FONT,
            bg=AppSettings.BUTTON_COLOR,
            command=self.add_employee
        )

        add_button.pack(pady=10)


        table_frame = tk.Frame(self.frame)
        table_frame.pack(expand=True, fill="both", padx=10, pady=10)

        self.table = ttk.Treeview(
            table_frame,
            columns=("id", "name", "email", "phone", "role"),
            show="headings",
            height=AppSettings.TREEVIEW_HEIGHT
        )

        for col, text, width in (
            ("id", "ID", 50),
            ("name", "Name", 180),
            ("email", "Email", 200),
            ("phone", "Phone", 110),
            ("role", "Role", 90),
        ):
            self.table.heading(col, text=text)
            self.table.column(col, width=width)

        self.table.pack(expand=True, fill="both")


        button_row = tk.Frame(
            self.frame,
            bg=AppSettings.BACKGROUND_COLOR
        )

        button_row.pack(pady=8)


        delete_button = tk.Button(
            button_row,
            text="Delete Selected User",
            font=AppSettings.BUTTON_FONT,
            bg=AppSettings.ERROR_COLOR,
            command=self.delete_user
        )

        delete_button.grid(row=0, column=0, padx=5)


        refresh_button = tk.Button(
            button_row,
            text="Refresh",
            font=AppSettings.BUTTON_FONT,
            command=self.load_users
        )

        refresh_button.grid(row=0, column=1, padx=5)


        back_button = tk.Button(
            self.frame,
            text="Back",
            font=AppSettings.BUTTON_FONT,
            command=self.back
        )

        back_button.pack(pady=10)



    def add_employee(self):
        """
        Validates the form and adds a new employee.
        """

        full_name = self.entries["Full Name"].get().strip()
        email = self.entries["Email"].get().strip()
        phone = self.entries["Phone"].get().strip()
        password = self.entries["Password"].get()

        if Validation.is_empty(full_name) or not Validation.is_valid_name(full_name):
            messagebox.showerror("Error", "Enter a valid full name")
            return

        if not Validation.is_valid_email(email):
            messagebox.showerror("Error", "Enter a valid email address")
            return

        if not Validation.is_valid_phone(phone):
            messagebox.showerror("Error", "Enter a valid 10-digit phone number")
            return

        if not Validation.is_valid_password(password):
            messagebox.showerror(
                "Error",
                "Password must be at least 8 characters and include an "
                "uppercase letter, a lowercase letter, a digit and a "
                "special character (@$!%*?&)"
            )
            return

        employee = Employee(
            full_name=full_name,
            email=email,
            password=hash_password(password),
            phone=phone
        )

        result = self.controller.add_employee(employee)

        if result:
            messagebox.showinfo("Success", "Employee added successfully")

            for entry in self.entries.values():
                entry.delete(0, tk.END)

            self.load_users()

        else:
            messagebox.showerror(
                "Error",
                "Could not add employee (email may already be registered)"
            )



    def load_users(self):
        """
        Loads all users into the table.
        """

        for row in self.table.get_children():
            self.table.delete(row)

        users = self.controller.get_all_users()

        for u in users:
            self.table.insert(
                "",
                tk.END,
                values=(u.user_id, u.full_name, u.email, u.phone, u.role)
            )



    def delete_user(self):
        """
        Deletes the selected user.
        """

        selected = self.table.selection()

        if not selected:
            messagebox.showerror("Error", "Select a user first")
            return

        values = self.table.item(selected[0], "values")
        user_id = int(values[0])

        if user_id == self.user.user_id:
            messagebox.showerror("Error", "You cannot delete your own account")
            return

        confirm = messagebox.askyesno(
            "Confirm",
            f"Delete user '{values[1]}'? This cannot be undone."
        )

        if not confirm:
            return

        result = self.controller.delete_user(user_id)

        if result:
            messagebox.showinfo("Success", "User deleted successfully")
            self.load_users()
        else:
            messagebox.showerror("Error", "Could not delete user")



    def back(self):
        """
        Returns to admin dashboard.
        """

        self.frame.destroy()

        from views.admin_view import AdminView

        AdminView(self.root, self.user)
