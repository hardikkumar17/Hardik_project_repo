import os
import sys

# Allow running this file directly (e.g. `python database/insert_default_data.py`)
# as well as as a module by making sure the project root is on sys.path.
sys.path.insert(
    0,
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from database.connection import DatabaseConnection
from utils.password import hash_password
from config.constants import Role


class InsertDefaultData:

    def __init__(self):
        self.db = DatabaseConnection("complaint_management")
        self.db.connect()

        self.connection = self.db.get_connection()
        self.cursor = self.db.get_cursor()

    def insert_admin(self):
        """
        Inserts the default admin if it does not already exist.
        """

        email = "admin@gmail.com"

        self.cursor.execute(
            "SELECT * FROM users WHERE email = %s",
            (email,)
        )

        if self.cursor.fetchone():
            print("Default Admin already exists.")
            return

        query = """
        INSERT INTO users
        (
            full_name,
            email,
            password,
            phone,
            role
        )
        VALUES
        (
            %s,
            %s,
            %s,
            %s,
            %s
        )
        """

        values = (
            "System Administrator",
            "admin@gmail.com",
            hash_password("Admin@123"),
            "9999999999",
            Role.ADMIN
        )

        self.cursor.execute(query, values)

        print("Default Admin inserted.")

    def insert_categories(self):
        """
        Inserts default complaint categories.
        """

        categories = [
            "Electricity",
            "Water Supply",
            "Road",
            "Garbage",
            "Internet",
            "Drainage",
            "Street Light",
            "Public Transport",
            "Other"
        ]

        for category in categories:

            self.cursor.execute(
                "SELECT category_id FROM categories WHERE category_name=%s",
                (category,)
            )

            if self.cursor.fetchone() is None:

                self.cursor.execute(
                    "INSERT INTO categories(category_name) VALUES(%s)",
                    (category,)
                )

                print(f"{category} inserted.")

    def insert_default_data(self):

        try:

            self.insert_admin()
            self.insert_categories()

            self.connection.commit()

            print("\nDefault data inserted successfully.")

        except Exception as e:

            self.connection.rollback()
            print("Error:", e)

        finally:
            self.db.close()


if __name__ == "__main__":

    obj = InsertDefaultData()
    obj.insert_default_data()
   
    