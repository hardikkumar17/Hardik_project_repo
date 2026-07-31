from mysql.connector import Error

from database.connection import DatabaseConnection


class BaseDAO:
    """
    Base class for all DAO classes.

    Provides:
    - Database connection
    - Cursor
    - Execute query
    - Fetch one
    - Fetch all
    - Commit
    - Rollback
    - Close connection
    """


    def __init__(self):

        self.db = DatabaseConnection()

        self.db.connect()

        self.connection = (
            self.db.get_connection()
        )

        self.cursor = (
            self.db.get_cursor()
        )



    # =========================
    # INSERT / UPDATE / DELETE
    # =========================

    def execute_query(self, query, values=None):
        """
        Executes INSERT, UPDATE, DELETE queries.
        """

        try:

            if self.cursor is None:
                return False


            self.cursor.execute(
                query,
                values
            )


            self.connection.commit()


            return True



        except Error as e:

            print(
                "Query Execution Error:",
                e
            )


            self.rollback()


            return False



    # =========================
    # INSERT ID
    # =========================

    def execute_insert(self, query, values=None):
        """
        Executes INSERT query and returns
        generated primary key.
        """

        try:

            if self.cursor is None:
                return None


            self.cursor.execute(
                query,
                values
            )


            self.connection.commit()


            return self.cursor.lastrowid



        except Error as e:

            print(
                "Insert Error:",
                e
            )


            self.rollback()


            return None



    # =========================
    # FETCH ONE
    # =========================

    def fetch_one(self, query, values=None):
        """
        Executes SELECT query and returns one row.
        """

        try:

            self.cursor.execute(
                query,
                values
            )


            return self.cursor.fetchone()



        except Error as e:

            print(
                "Fetch One Error:",
                e
            )


            return None



    # =========================
    # FETCH ALL
    # =========================

    def fetch_all(self, query, values=None):
        """
        Executes SELECT query and returns all rows.
        """

        try:

            self.cursor.execute(
                query,
                values
            )


            return self.cursor.fetchall()



        except Error as e:

            print(
                "Fetch All Error:",
                e
            )


            return []



    # =========================
    # COMMIT
    # =========================

    def commit(self):
        """
        Commits current transaction.
        """

        try:

            if self.connection:

                self.connection.commit()



        except Error as e:

            print(
                "Commit Error:",
                e
            )



    # =========================
    # ROLLBACK
    # =========================

    def rollback(self):
        """
        Rolls back current transaction.
        """

        try:

            if self.connection:

                self.connection.rollback()



        except Error as e:

            print(
                "Rollback Error:",
                e
            )



    # =========================
    # CLOSE
    # =========================

    def close(self):
        """
        Closes database connection.
        """

        self.db.close()