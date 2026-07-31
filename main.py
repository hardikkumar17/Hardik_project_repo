import tkinter as tk

from config.settings import AppSettings
from views.login_view import LoginView


class ComplaintManagementApp:
    """
    Main application class.
    """

    def __init__(self):

        self.root = tk.Tk()

        self.setup_window()


        LoginView(
            self.root
        )



    def setup_window(self):
        """
        Configures main application window.
        """


        self.root.title(
            AppSettings.APP_NAME
        )


        width = AppSettings.WINDOW_WIDTH

        height = AppSettings.WINDOW_HEIGHT



        screen_width = self.root.winfo_screenwidth()

        screen_height = self.root.winfo_screenheight()



        x = int(
            (screen_width - width) / 2
        )

        y = int(
            (screen_height - height) / 2
        )



        self.root.geometry(
            f"{width}x{height}+{x}+{y}"
        )



        self.root.minsize(
            AppSettings.MIN_WIDTH,
            AppSettings.MIN_HEIGHT
        )


        self.root.configure(
            bg=AppSettings.BACKGROUND_COLOR
        )



        # Mac window appearance

        self.root.resizable(
            True,
            True
        )



    def run(self):
        """
        Starts the application.
        """

        self.root.mainloop()



if __name__ == "__main__":

    app = ComplaintManagementApp()

    app.run()