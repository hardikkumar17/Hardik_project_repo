from dao.base_dao import BaseDAO
from models.user import User
from utils.password import verify_password


class UserDAO(BaseDAO):
    """
    Handles all database operations related to users table.
    """


    def __init__(self):

        super().__init__()



    def _create_user(self, row):
        """
        Converts database row into User object.
        """

        if row is None:

            return None


        return User(

            user_id=row[0],

            full_name=row[1],

            email=row[2],

            password=row[3],

            phone=row[4],

            role=row[5],

            created_at=row[6]

        )



    # =========================
    # ADD USER
    # =========================

    def add_user(self, user):
        """
        Adds new user.
        """


        query = """

            INSERT INTO users
            (
                full_name,
                email,
                password,
                phone,
                role,
                created_at
            )

            VALUES
            (%s,%s,%s,%s,%s,%s)

        """


        values = (

            user.full_name,

            user.email,

            user.password,

            user.phone,

            user.role,

            user.created_at

        )


        return self.execute_query(
            query,
            values
        )



    # =========================
    # LOGIN
    # =========================

    def login(self, email, password):
        """
        Authenticates user.

        Passwords are stored hashed (see utils.password.hash_password),
        so we fetch the user by email only and then verify the
        supplied plaintext password against the stored hash -- we
        can never match a hash with a plain SQL equality check.
        """


        query = """

            SELECT *
            FROM users
            WHERE email=%s

        """


        result = self.fetch_one(

            query,

            (email,)

        )


        user = self._create_user(
            result
        )


        if user is None:
            return None


        if not verify_password(password, user.password):
            return None


        return user



    # =========================
    # GET USER BY ID
    # =========================

    def get_user_by_id(self, user_id):
        """
        Returns user by id.
        """


        query = """

            SELECT *
            FROM users
            WHERE user_id=%s

        """


        result = self.fetch_one(

            query,

            (user_id,)

        )


        return self._create_user(
            result
        )



    # =========================
    # GET USER BY EMAIL
    # =========================

    def get_user_by_email(self, email):
        """
        Returns user by email.
        """


        query = """

            SELECT *
            FROM users
            WHERE email=%s

        """


        result = self.fetch_one(

            query,

            (email,)

        )


        return self._create_user(
            result
        )



    # =========================
    # GET ALL USERS
    # =========================

    def get_all_users(self):
        """
        Returns all users.
        """


        query = """

            SELECT *
            FROM users
            ORDER BY created_at ASC

        """


        rows = self.fetch_all(
            query
        )


        users = []


        for row in rows:

            users.append(
                self._create_user(row)
            )


        return users



    # =========================
    # GET USERS BY ROLE
    # =========================

    def get_users_by_role(self, role):
        """
        Returns users according to role.
        """


        query = """

            SELECT *
            FROM users
            WHERE role=%s
            ORDER BY full_name ASC

        """


        rows = self.fetch_all(

            query,

            (role,)

        )


        users = []


        for row in rows:

            users.append(
                self._create_user(row)
            )


        return users



    # =========================
    # UPDATE USER
    # =========================

    def update_user(self, user):
        """
        Updates user details.
        """


        query = """

            UPDATE users

            SET

                full_name=%s,
                email=%s,
                password=%s,
                phone=%s,
                role=%s

            WHERE user_id=%s

        """


        values = (

            user.full_name,

            user.email,

            user.password,

            user.phone,

            user.role,

            user.user_id

        )


        return self.execute_query(

            query,

            values

        )



    # =========================
    # UPDATE PASSWORD
    # =========================

    def update_password(self, user_id, hashed_password):
        """
        Updates only the password of a user. Kept separate from
        update_user() so that changing a password never touches
        (or accidentally overwrites) the user's other fields.
        """


        query = """

            UPDATE users

            SET

                password=%s

            WHERE user_id=%s

        """


        values = (

            hashed_password,

            user_id

        )


        return self.execute_query(

            query,

            values

        )



    # =========================
    # DELETE USER
    # =========================

    def delete_user(self, user_id):
        """
        Deletes user.
        """


        query = """

            DELETE FROM users
            WHERE user_id=%s

        """


        return self.execute_query(

            query,

            (user_id,)

        )



    # =========================
    # COUNT USERS
    # =========================

    def get_total_users(self):
        """
        Returns total number of users.
        """


        query = """

            SELECT COUNT(*)
            FROM users

        """


        result = self.fetch_one(
            query
        )


        return result[0]