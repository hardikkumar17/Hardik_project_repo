import tkinter as tk
from tkinter import messagebox
from datetime import datetime
import os
from utils.image_handler import ImageHandler

from config.settings import AppSettings
from config.constants import Priority, Status

from controllers.complaint_controller import ComplaintController
from models.complaint import Complaint


class ComplaintView:
    """
    Handles complaint creation interface.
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


        self.categories = []
        self.selected_image_path = ""

        self.create_widgets()
        self.load_categories()



    def create_widgets(self):
        """
        Creates complaint form widgets.
        """

        title = tk.Label(
            self.frame,
            text="Register Complaint",
            font=AppSettings.TITLE_FONT,
            bg=AppSettings.BACKGROUND_COLOR,
            fg=AppSettings.TEXT_COLOR
        )

        title.pack(
            pady=15
        )


        self.category_var = tk.StringVar()


        category_label = tk.Label(
            self.frame,
            text="Category",
            font=AppSettings.NORMAL_FONT,
            bg=AppSettings.BACKGROUND_COLOR,
            fg="#000000"
        )

        category_label.pack()


        self.category_menu = tk.OptionMenu(
            self.frame,
            self.category_var,
            ""
        )

        self.category_menu.pack(
            pady=5
        )



        title_label = tk.Label(
            self.frame,
            text="Complaint Title",
            font=AppSettings.NORMAL_FONT,
            bg=AppSettings.BACKGROUND_COLOR,
            fg="#000000"
        )

        title_label.pack()



        self.title_entry = tk.Entry(
            self.frame,
            font=AppSettings.NORMAL_FONT,
            width=40
        )

        self.title_entry.pack(
            pady=5
        )



        description_label = tk.Label(
            self.frame,
            text="Description",
            font=AppSettings.NORMAL_FONT,
            bg=AppSettings.BACKGROUND_COLOR,
            fg="#000000"
        )

        description_label.pack()



        self.description_text = tk.Text(
            self.frame,
            height=5,
            width=40,
            font=AppSettings.NORMAL_FONT
        )

        self.description_text.pack(
            pady=5
        )



        location_label = tk.Label(
            self.frame,
            text="Location",
            font=AppSettings.NORMAL_FONT,
            bg=AppSettings.BACKGROUND_COLOR,
            fg="#000000"
        )

        location_label.pack()



        self.location_entry = tk.Entry(
            self.frame,
            font=AppSettings.NORMAL_FONT,
            width=40
        )

        self.location_entry.pack(
            pady=5
        )

        photo_label = tk.Label(
            self.frame,
            text="Attach Photo (optional)",
            font=AppSettings.NORMAL_FONT,
            bg=AppSettings.BACKGROUND_COLOR,
            fg="#000000"
        )
        photo_label.pack()

        self.photo_status_label = tk.Label(
            self.frame,
            text="No image selected",
            font=AppSettings.NORMAL_FONT,
            bg=AppSettings.BACKGROUND_COLOR,
            fg="#000000"
        )
        self.photo_status_label.pack()

        choose_image_button = tk.Button(
            self.frame,
            text="Choose Image",
            font=AppSettings.BUTTON_FONT,
            command=self.choose_image
        )
        choose_image_button.pack(pady=5)


        submit_button = tk.Button(
            self.frame,
            text="Submit Complaint",
            font=AppSettings.BUTTON_FONT,
            bg=AppSettings.BUTTON_COLOR,
            command=self.submit_complaint
        )

        submit_button.pack(
            pady=15
        )



        back_button = tk.Button(
            self.frame,
            text="Back",
            font=AppSettings.BUTTON_FONT,
            command=self.back
        )

        back_button.pack()



    def load_categories(self):
        """
        Loads complaint categories.
        """

        self.categories = (
            self.controller
            .get_all_categories()
        )


        print("Number of categories:", len(self.categories))

        menu = self.category_menu["menu"]

        menu.delete(
            0,
            "end"
        )


        for category in self.categories:

            menu.add_command(
                label=category.category_name,
                command=lambda c=category:
                self.category_var.set(
                    c.category_name
                )
            )

    def choose_image(self):
        """
        Opens file dialog for the user to attach a photo to the
        complaint. Validates the selection and stores the raw
        file path -- the actual copy into the uploads folder
        happens on submit, so cancelling the form doesn't leave
        an orphaned file behind.
        """
        file_path = ImageHandler.select_image()

        if not file_path:
            return

        if not ImageHandler.is_valid_image(file_path):
            messagebox.showerror(
                "Error",
                "Please select a valid image file "
                "(jpg, jpeg, png, gif, bmp, webp)"
            )
            return

        self.selected_image_path = file_path
        self.photo_status_label.config(
            text=os.path.basename(file_path)
        )

    def submit_complaint(self):
        """
        Creates complaint object and submits it.
        """


        selected_category = None


        for category in self.categories:

            if (
                category.category_name ==
                self.category_var.get()
            ):

                selected_category = category

                break



        if selected_category is None:

            messagebox.showerror(
                "Error",
                "Please select category"
            )

            return



        if self.title_entry.get().strip() == "":

            messagebox.showerror(
                "Error",
                "Complaint title cannot be empty"
            )

            return



        description = self.description_text.get(
            "1.0",
            tk.END
        ).strip()


        if description == "":

            messagebox.showerror(
                "Error",
                "Description cannot be empty"
            )

            return

        saved_image_path = ""

        if self.selected_image_path:
            try:
                saved_image_path = ImageHandler.save_image(
                    self.selected_image_path
                )
            except OSError as e:
                print("Image Save Error:", e)
                messagebox.showerror(
                    "Error",
                    "Unable to save the attached image. "
                    "The complaint will be submitted without it."
                )
                saved_image_path = ""

        complaint = Complaint(

            complaint_number=
                "CMP" +
                datetime.now().strftime(
                    "%Y%m%d%H%M%S"
                ),

            customer_id=
                self.user.user_id,

            category_id=
                selected_category.category_id,

            title=
                self.title_entry.get(),

            description=
                description,

            location=
                self.location_entry.get(),

            image_path=saved_image_path,

            priority=
                Priority.MEDIUM,

            status=
                Status.SUBMITTED,

            created_at=
                datetime.now(),

            updated_at=
                datetime.now()
        )



        result = self.controller.create_complaint(
            complaint
        )



        if result:

            messagebox.showinfo(
                "Success",
                "Complaint registered successfully"
            )

            self.clear_fields()


        else:

            messagebox.showerror(
                "Error",
                "Unable to register complaint"
            )



    def clear_fields(self):
        """
        Clears complaint form.
        """

        self.title_entry.delete(
            0,
            tk.END
        )


        self.description_text.delete(
            "1.0",
            tk.END
        )


        self.location_entry.delete(
            0,
            tk.END
        )


        self.category_var.set(
            ""
        )

        self.selected_image_path = ""
        self.photo_status_label.config(text="No image selected")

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