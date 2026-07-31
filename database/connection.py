import mysql.connector
from mysql.connector import Error

from config.db_config import DatabaseConfig


class DatabaseConnection:
    """
    Handles connection to the MySQL database.
    """


    def __init__(self, database="complaint_management"):

        self.host = DatabaseConfig.HOST

        self.user = DatabaseConfig.USER

        self.password = DatabaseConfig.PASSWORD

        self.database = database


        self.connection = None

        self.cursor = None



    def connect(self):
        """
        Creates connection to MySQL database.
        """

        try:

            self.connection = mysql.connector.connect(

                host=self.host,

                user=self.user,

                password=self.password,

                database=self.database

            )


            if self.connection.is_connected():

                self.cursor = (
                    self.connection.cursor()
                )


                print(
                    "\nConnected to MySQL Successfully."
                )



        except Error as e:

            print(
                "\nDatabase Connection Error:",
                e
            )



    def get_connection(self):
        """
        Returns connection object.
        """

        return self.connection



    def get_cursor(self):
        """
        Returns cursor object.
        """

        return self.cursor



    def commit(self):
        """
        Saves changes.
        """

        if self.connection:

            self.connection.commit()



    def rollback(self):
        """
        Rolls back transaction.
        """

        if self.connection:

            self.connection.rollback()



    def close(self):
        """
        Closes database connection.
        """

        if self.cursor:

            self.cursor.close()



        if (
            self.connection
            and self.connection.is_connected()
        ):

            self.connection.close()


            print(
                "\nDatabase Connection Closed."
            )