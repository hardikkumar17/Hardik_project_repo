import os
import sys

# Allow running this file directly (e.g. `python database/create_tables.py`)
# as well as as a module (`python -m database.create_tables`) by making
# sure the project root is on sys.path either way.
sys.path.insert(
    0,
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from mysql.connector import Error

from database.connection import DatabaseConnection


class CreateTables:
    """
    Creates the Complaint Management System database
    and all required tables.
    """

    def __init__(self):

        # Connect to MySQL server (without selecting a database)
        self.db = DatabaseConnection(database=None)
        self.db.connect()

        self.connection = self.db.get_connection()
        self.cursor = self.db.get_cursor()

    def create_database(self):
        """
        Creates database if it does not exist.
        """

        self.cursor.execute(
            "CREATE DATABASE IF NOT EXISTS complaint_management"
        )

        self.cursor.execute(
            "USE complaint_management"
        )

        print("Database created successfully.")

    def create_users_table(self):
        """
        Creates users table.
        """

        query = """
        CREATE TABLE IF NOT EXISTS users(

            user_id INT AUTO_INCREMENT PRIMARY KEY,

            full_name VARCHAR(100) NOT NULL,

            email VARCHAR(100) UNIQUE NOT NULL,

            password VARCHAR(255) NOT NULL,

            phone VARCHAR(15),

            role ENUM(
                'admin',
                'employee',
                'customer'
            ) NOT NULL,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )
        """

        self.cursor.execute(query)

        print("Users table created.")

    def create_categories_table(self):
        """
        Creates categories table.
        """

        query = """
        CREATE TABLE IF NOT EXISTS categories(

            category_id INT AUTO_INCREMENT PRIMARY KEY,

            category_name VARCHAR(100) UNIQUE NOT NULL,

            description TEXT,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )
        """

        self.cursor.execute(query)

        print("Categories table created.")

    def create_complaints_table(self):
        """
        Creates complaints table.
        """

        query = """
        CREATE TABLE IF NOT EXISTS complaints(

            complaint_id INT AUTO_INCREMENT PRIMARY KEY,

            complaint_number VARCHAR(20) UNIQUE NOT NULL,

            customer_id INT NOT NULL,

            category_id INT NOT NULL,

            assigned_employee_id INT DEFAULT NULL,

            title VARCHAR(200) NOT NULL,

            description TEXT,

            priority ENUM(
                'Low',
                'Medium',
                'High'
            ) DEFAULT 'Medium',

            status ENUM(
                'Submitted',
                'Under Review',
                'Assigned',
                'In Progress',
                'Resolved',
                'Closed'
            ) DEFAULT 'Submitted',

            location VARCHAR(255),

            image_path VARCHAR(255),

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            ON UPDATE CURRENT_TIMESTAMP,

            FOREIGN KEY(customer_id)
            REFERENCES users(user_id)
            ON DELETE CASCADE,

            FOREIGN KEY(category_id)
            REFERENCES categories(category_id)
            ON DELETE RESTRICT,

            FOREIGN KEY(assigned_employee_id)
            REFERENCES users(user_id)
            ON DELETE SET NULL

        )
        """

        self.cursor.execute(query)

        print("Complaints table created.")

    def create_history_table(self):
        """
        Creates complaint history table.
        """

        query = """
        CREATE TABLE IF NOT EXISTS complaint_history(

            history_id INT AUTO_INCREMENT PRIMARY KEY,

            complaint_id INT NOT NULL,

            status ENUM(
                'Submitted',
                'Under Review',
                'Assigned',
                'In Progress',
                'Resolved',
                'Closed'
            ) NOT NULL,

            remarks TEXT,

            updated_by INT NOT NULL,

            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY(complaint_id)
            REFERENCES complaints(complaint_id)
            ON DELETE CASCADE,

            FOREIGN KEY(updated_by)
            REFERENCES users(user_id)
            ON DELETE CASCADE

        )
        """

        self.cursor.execute(query)

        print("Complaint History table created.")

    def create_feedback_table(self):
        """
        Creates feedback table.
        """

        query = """
        CREATE TABLE IF NOT EXISTS feedback(

            feedback_id INT AUTO_INCREMENT PRIMARY KEY,

            complaint_id INT NOT NULL,

            customer_id INT NOT NULL,

            rating TINYINT NOT NULL
            CHECK (rating BETWEEN 1 AND 5),

            comments TEXT,

            feedback_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY(complaint_id)
            REFERENCES complaints(complaint_id)
            ON DELETE CASCADE,

            FOREIGN KEY(customer_id)
            REFERENCES users(user_id)
            ON DELETE CASCADE

        )
        """

        self.cursor.execute(query)

        print("Feedback table created.")

    def insert_default_categories(self):
        """
        Inserts default complaint categories.
        """

        query = """
        INSERT IGNORE INTO categories
        (category_name, description)
        VALUES
        (%s,%s),
        (%s,%s),
        (%s,%s),
        (%s,%s),
        (%s,%s)
        """

        values = (
            "Water Supply", "Water related complaints",
            "Electricity", "Electricity related complaints",
            "Road", "Road and pothole complaints",
            "Garbage", "Garbage collection complaints",
            "Street Light", "Street light complaints"
        )

        self.cursor.execute(query, values)

        print("Default categories inserted.")

    def create_all_tables(self):
        """
        Creates database and all tables.
        """

        try:

            self.create_database()

            self.create_users_table()

            self.create_categories_table()

            self.create_complaints_table()

            self.create_history_table()

            self.create_feedback_table()

            self.insert_default_categories()

            self.connection.commit()

            print("\nAll tables created successfully.")

        except Error as e:

            self.connection.rollback()

            print("Error:", e)

        finally:

            self.db.close()


if __name__ == "__main__":

    obj = CreateTables()

    obj.create_all_tables()