import tkinter as tk
from tkinter import messagebox

from config.settings import AppSettings
from controllers.admin_controller import AdminController
from models.category import Category



class CategoryView:
    """
    Admin category management interface.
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

        self.load_categories()



    def create_widgets(self):
        """
        Creates category management widgets.
        """


        title = tk.Label(
            self.frame,
            text="Manage Categories",
            font=AppSettings.TITLE_FONT,
            bg=AppSettings.BACKGROUND_COLOR,
            fg=AppSettings.TEXT_COLOR
        )

        title.pack(
            pady=20
        )



        name_label = tk.Label(
            self.frame,
            text="Category Name",
            font=AppSettings.NORMAL_FONT,
            bg=AppSettings.BACKGROUND_COLOR,
            fg="#000000"
        )

        name_label.pack()



        self.name_entry = tk.Entry(
            self.frame,
            font=AppSettings.NORMAL_FONT,
            width=35
        )

        self.name_entry.pack(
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



        self.description_entry = tk.Entry(
            self.frame,
            font=AppSettings.NORMAL_FONT,
            width=35
        )

        self.description_entry.pack(
            pady=5
        )



        add_button = tk.Button(
            self.frame,
            text="Add Category",
            font=AppSettings.BUTTON_FONT,
            bg=AppSettings.BUTTON_COLOR,
            command=self.add_category
        )

        add_button.pack(
            pady=8
        )



        self.listbox = tk.Listbox(
            self.frame,
            width=50,
            height=10,
            font=AppSettings.NORMAL_FONT
        )

        self.listbox.pack(
            pady=10
        )



        delete_button = tk.Button(
            self.frame,
            text="Delete Category",
            font=AppSettings.BUTTON_FONT,
            bg=AppSettings.ERROR_COLOR,
            command=self.delete_category
        )

        delete_button.pack(
            pady=8
        )



        refresh_button = tk.Button(
            self.frame,
            text="Refresh",
            font=AppSettings.BUTTON_FONT,
            command=self.load_categories
        )

        refresh_button.pack(
            pady=8
        )



        back_button = tk.Button(
            self.frame,
            text="Back",
            font=AppSettings.BUTTON_FONT,
            command=self.back
        )

        back_button.pack(
            pady=10
        )



    def add_category(self):
        """
        Adds a new category.
        """

        name = self.name_entry.get()

        description = self.description_entry.get()


        if name.strip() == "":

            messagebox.showerror(
                "Error",
                "Category name cannot be empty"
            )

            return



        category = Category(

            category_name=name,

            description=description

        )


        result = self.controller.add_category(
            category
        )


        if result:

            messagebox.showinfo(
                "Success",
                "Category added successfully"
            )


            self.name_entry.delete(
                0,
                tk.END
            )

            self.description_entry.delete(
                0,
                tk.END
            )


            self.load_categories()



    def load_categories(self):
        """
        Loads all categories.
        """

        self.listbox.delete(
            0,
            tk.END
        )


        categories = (
            self.controller
            .get_all_categories()
        )

        self.categories = categories


        for row_number, category in enumerate(categories, start=1):

            self.listbox.insert(

                tk.END,

                f"{row_number} - {category.category_name}"

            )


    def delete_category(self):
        """
        Deletes selected category.
        """

        selected = self.listbox.curselection()


        if not selected:

            messagebox.showerror(
                "Error",
                "Select a category first"
            )

            return



        data = self.listbox.get(
            selected[0]
        )


        category_id = int(
            data.split("-")[0]
        )



        result = self.controller.delete_category(
            category_id
        )


        if result:

            messagebox.showinfo(
                "Success",
                "Category deleted successfully"
            )

            self.load_categories()


        else:

            messagebox.showerror(
                "Error",
                "Category is already used by complaints"
            )



    def back(self):
        """
        Returns to admin dashboard.
        """

        self.frame.destroy()


        from views.admin_view import AdminView


        AdminView(
            self.root,
            self.user
        )