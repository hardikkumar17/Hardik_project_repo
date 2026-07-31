from dao.base_dao import BaseDAO
from models.complaint import Complaint


class ComplaintDAO(BaseDAO):
    """
    Handles all database operations related to the complaints table.
    """

    def __init__(self):
        super().__init__()


    def _create_complaint(self, row):
        """
        Converts a database row into a Complaint object.
        """

        if row is None:
            return None


        return Complaint(
            complaint_id=row[0],
            complaint_number=row[1],
            customer_id=row[2],
            category_id=row[3],
            assigned_employee_id=row[4],
            title=row[5],
            description=row[6],
            priority=row[7],
            status=row[8],
            location=row[9],
            image_path=row[10],
            created_at=row[11],
            updated_at=row[12]
        )



    # =========================
    # CREATE COMPLAINT
    # =========================

    def add_complaint(self, complaint):
        """
        Adds a new complaint.
        """

        query = """
            INSERT INTO complaints
            (
                complaint_number,
                customer_id,
                category_id,
                assigned_employee_id,
                title,
                description,
                priority,
                status,
                location,
                image_path,
                created_at,
                updated_at
            )
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """


        values = (
            complaint.complaint_number,
            complaint.customer_id,
            complaint.category_id,
            complaint.assigned_employee_id,
            complaint.title,
            complaint.description,
            complaint.priority,
            complaint.status,
            complaint.location,
            complaint.image_path,
            complaint.created_at,
            complaint.updated_at
        )


        return self.execute_query(
            query,
            values
        )



    # =========================
    # FETCH COMPLAINTS
    # =========================

    def get_complaint_by_id(self, complaint_id):
        """
        Returns complaint by ID.
        """

        query = """
            SELECT *
            FROM complaints
            WHERE complaint_id=%s
        """


        result = self.fetch_one(
            query,
            (complaint_id,)
        )


        return self._create_complaint(result)



    def get_complaint_by_number(self, complaint_number):
        """
        Returns complaint by complaint number.
        """

        query = """
            SELECT *
            FROM complaints
            WHERE complaint_number=%s
        """


        result = self.fetch_one(
            query,
            (complaint_number,)
        )


        return self._create_complaint(result)



    def get_all_complaints(self):
        """
        Returns all complaints.
        """

        query = """
            SELECT *
            FROM complaints
            ORDER BY created_at DESC
        """


        results = self.fetch_all(query)


        return [
            self._create_complaint(row)
            for row in results
        ]



    def get_complaints_by_customer(self, customer_id):
        """
        Returns customer complaints.
        """

        query = """
            SELECT *
            FROM complaints
            WHERE customer_id=%s
            ORDER BY created_at DESC
        """


        results = self.fetch_all(
            query,
            (customer_id,)
        )


        return [
            self._create_complaint(row)
            for row in results
        ]



    def get_complaints_by_employee(self, employee_id):
        """
        Returns employee assigned complaints.
        """

        query = """
            SELECT *
            FROM complaints
            WHERE assigned_employee_id=%s
            ORDER BY created_at DESC
        """


        results = self.fetch_all(
            query,
            (employee_id,)
        )


        return [
            self._create_complaint(row)
            for row in results
        ]



    def get_complaints_by_status(self, status):
        """
        Returns complaints by status, with customer, category
        and employee names joined in -- same row shape as
        get_all_complaints_with_details(), so the admin table
        displays correctly however it was filtered.
        """

        query = """
            SELECT
                c.complaint_id,
                c.complaint_number,
                customer.full_name,
                cat.category_name,
                c.title,
                c.priority,
                c.status,
                IFNULL(employee.full_name,'Not Assigned'),
                c.created_at

            FROM complaints c

            INNER JOIN users customer
                ON c.customer_id = customer.user_id

            INNER JOIN categories cat
                ON c.category_id = cat.category_id

            LEFT JOIN users employee
                ON c.assigned_employee_id = employee.user_id

            WHERE c.status=%s

            ORDER BY c.created_at ASC
        """


        return self.fetch_all(
            query,
            (status,)
        )


    # =========================
    # ADMIN SEARCH
    # =========================

    def search_complaints(self, keyword):
        """
        Searches complaints for admin view.
        """

        query = """
            SELECT
                c.complaint_id,
                c.complaint_number,
                customer.full_name,
                cat.category_name,
                c.title,
                c.priority,
                c.status,
                IFNULL(employee.full_name,'Not Assigned'),
                c.created_at

            FROM complaints c

            INNER JOIN users customer
                ON c.customer_id = customer.user_id

            INNER JOIN categories cat
                ON c.category_id = cat.category_id

            LEFT JOIN users employee
                ON c.assigned_employee_id = employee.user_id

            WHERE c.complaint_number LIKE %s
            OR c.title LIKE %s

            ORDER BY c.created_at ASC
        """


        value = f"%{keyword}%"


        return self.fetch_all(
            query,
            (value, value)
        )


    def get_all_complaints_for_admin(self):
        """
        Returns complaint data for admin table.
        """

        query = """
            SELECT
                c.complaint_id,
                c.complaint_number,
                c.customer_id,
                c.title,
                c.priority,
                c.status,
                c.assigned_employee_id

            FROM complaints c

            ORDER BY c.created_at DESC
        """


        return self.fetch_all(query)



    # =========================
    # UPDATE COMPLAINT
    # =========================

    def update_complaint(self, complaint):

        query = """
            UPDATE complaints
            SET
                category_id=%s,
                assigned_employee_id=%s,
                title=%s,
                description=%s,
                priority=%s,
                status=%s,
                location=%s,
                image_path=%s,
                updated_at=%s

            WHERE complaint_id=%s
        """


        values = (
            complaint.category_id,
            complaint.assigned_employee_id,
            complaint.title,
            complaint.description,
            complaint.priority,
            complaint.status,
            complaint.location,
            complaint.image_path,
            complaint.updated_at,
            complaint.complaint_id
        )


        return self.execute_query(
            query,
            values
        )



    def assign_employee(
            self,
            complaint_id,
            employee_id,
            updated_at
    ):
        """
        Assigns employee to complaint.
        """

        query = """
            UPDATE complaints
            SET
                assigned_employee_id=%s,
                updated_at=%s

            WHERE complaint_id=%s
        """


        return self.execute_query(
            query,
            (
                employee_id,
                updated_at,
                complaint_id
            )
        )



    def update_status(
            self,
            complaint_id,
            status,
            updated_at
    ):
        """
        Updates complaint status.
        """

        query = """
            UPDATE complaints
            SET
                status=%s,
                updated_at=%s

            WHERE complaint_id=%s
        """


        return self.execute_query(
            query,
            (
                status,
                updated_at,
                complaint_id
            )
        )



    def delete_complaint(self, complaint_id):
        """
        Deletes complaint.
        """

        query = """
            DELETE FROM complaints
            WHERE complaint_id=%s
        """


        return self.execute_query(
            query,
            (complaint_id,)
        )



    # =========================
    # ADMIN DETAILS
    # =========================

    def get_all_complaints_with_details(self):
        """
        Returns complaints with customer,
        category and employee names.
        """

        query = """
            SELECT
                c.complaint_id,
                c.complaint_number,
                customer.full_name,
                cat.category_name,
                c.title,
                c.priority,
                c.status,
                IFNULL(employee.full_name,'Not Assigned'),
                c.created_at

            FROM complaints c

            INNER JOIN users customer
                ON c.customer_id = customer.user_id

            INNER JOIN categories cat
                ON c.category_id = cat.category_id

            LEFT JOIN users employee
                ON c.assigned_employee_id = employee.user_id

            ORDER BY c.created_at ASC
        """


        return self.fetch_all(query)



    def get_total_complaints(self):
        """
        Returns total complaint count.
        """

        query = """
            SELECT COUNT(*)
            FROM complaints
        """


        result = self.fetch_one(query)

        return result[0]