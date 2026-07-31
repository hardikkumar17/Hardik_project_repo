import os
import shutil
import uuid
from tkinter import filedialog


class ImageHandler:
    """
    Handles image selection, saving and deletion.
    """

    ALLOWED_EXTENSIONS = (
        ".jpg",
        ".jpeg",
        ".png",
        ".gif",
        ".bmp",
        ".webp"
    )

    UPLOAD_FOLDER = "assets/uploads"

    @staticmethod
    def select_image():
        """
        Opens file dialog to select an image.
        Returns selected image path.
        """

        file_path = filedialog.askopenfilename(
            title="Select Image",
            filetypes=[
                ("Image Files", "*.jpg *.jpeg *.png *.gif *.bmp *.webp")
            ]
        )

        return file_path

    @staticmethod
    def is_valid_image(file_path):
        """
        Checks whether selected file is an image.
        """

        if not file_path:
            return False

        extension = os.path.splitext(file_path)[1].lower()

        return extension in ImageHandler.ALLOWED_EXTENSIONS

    @staticmethod
    def save_image(file_path):
        """
        Copies image to uploads folder.
        Returns destination path.
        """

        if not os.path.exists(ImageHandler.UPLOAD_FOLDER):
            os.makedirs(ImageHandler.UPLOAD_FOLDER)

        original_name = os.path.basename(file_path)
        extension = os.path.splitext(original_name)[1].lower()

        # Prefix with a UUID so two customers uploading e.g. "photo.jpg"
        # never overwrite each other's image.
        file_name = f"{uuid.uuid4().hex}{extension}"

        destination = os.path.join(
            ImageHandler.UPLOAD_FOLDER,
            file_name
        )

        shutil.copy(file_path, destination)

        return destination

    @staticmethod
    def delete_image(file_path):
        """
        Deletes image from uploads folder.
        """

        if os.path.exists(file_path):
            os.remove(file_path)
            return True

        return False