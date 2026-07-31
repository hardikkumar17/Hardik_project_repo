import tkinter as tk
from tkinter import messagebox
from datetime import datetime

from config.settings import AppSettings

from controllers.feedback_controller import FeedbackController
from models.feedback import Feedback


class FeedbackView:
    """
    Handles customer feedback interface.
    """

    def __init__(self, root, user):

        self.root = root
        self.user = user

        self.controller = FeedbackController()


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
        Creates feedback form widgets.
        """


        title = tk.Label(
            self.frame,
            text="Submit Feedback",
            font=AppSettings.TITLE_FONT,
            bg=AppSettings.BACKGROUND_COLOR,
            fg=AppSettings.TEXT_COLOR
        )

        title.pack(
            pady=20
        )



        complaint_label = tk.Label(
            self.frame,
            text="Complaint ID",
            font=AppSettings.NORMAL_FONT,
            fg="#000000",
            bg="#FFFFFF"
        )

        complaint_label.pack()



        self.complaint_entry = tk.Entry(
            self.frame,
            font=AppSettings.NORMAL_FONT,
            width=30
        )

        self.complaint_entry.pack(
            pady=5
        )



        rating_label = tk.Label(
            self.frame,
            text="Rating (1-5)",
            font=AppSettings.NORMAL_FONT,
            fg="#000000",
            bg="#FFFFFF"
        )

        rating_label.pack()



        self.rating_entry = tk.Entry(
            self.frame,
            font=AppSettings.NORMAL_FONT,
            width=30
        )

        self.rating_entry.pack(
            pady=5
        )



        comment_label = tk.Label(
            self.frame,
            text="Comments",
            font=AppSettings.NORMAL_FONT,
            fg="#000000",
            bg="#FFFFFF"
        )

        comment_label.pack()



        self.comment_text = tk.Text(
            self.frame,
            height=5,
            width=35,
            font=AppSettings.NORMAL_FONT
        )

        self.comment_text.pack(
            pady=5
        )



        submit_button = tk.Button(
            self.frame,
            text="Submit Feedback",
            font=AppSettings.BUTTON_FONT,
            bg=AppSettings.BUTTON_COLOR,
            command=self.submit_feedback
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



    def submit_feedback(self):
        """
        Creates feedback object and saves it.
        """

        try:

            complaint_id = int(
                self.complaint_entry.get().strip()
            )


            rating = int(
                self.rating_entry.get().strip()
            )


            if rating < 1 or rating > 5:

                messagebox.showerror(
                    "Error",
                    "Rating must be between 1 and 5"
                )

                return



            feedback = Feedback(

                complaint_id=complaint_id,

                customer_id=self.user.user_id,

                rating=rating,

                comments=self.comment_text.get(
                    "1.0",
                    tk.END
                ).strip(),

                feedback_date=datetime.now()

            )



            result = self.controller.add_feedback(
                feedback
            )



            if result:

                messagebox.showinfo(
                    "Success",
                    "Feedback submitted successfully"
                )

                self.clear_fields()


            else:

                messagebox.showerror(
                    "Error",
                    "Unable to submit feedback"
                )


        except ValueError:

            messagebox.showerror(
                "Error",
                "Enter valid complaint ID and rating"
            )



    def clear_fields(self):
        """
        Clears feedback form.
        """

        self.complaint_entry.delete(
            0,
            tk.END
        )

        self.rating_entry.delete(
            0,
            tk.END
        )

        self.comment_text.delete(
            "1.0",
            tk.END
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