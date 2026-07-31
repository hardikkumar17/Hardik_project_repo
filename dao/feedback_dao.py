from dao.base_dao import BaseDAO
from models.feedback import Feedback


class FeedbackDAO(BaseDAO):
    """
    Handles all database operations related to the feedback table.
    """

    def __init__(self):
        super().__init__()

    def _create_feedback(self, row):
        """
        Converts a database row into a Feedback object.
        """
        if row is None:
            return None

        return Feedback(
            feedback_id=row[0],
            complaint_id=row[1],
            customer_id=row[2],
            rating=row[3],
            comments=row[4],
            feedback_date=row[5]
        )

    def add_feedback(self, feedback):
        """
        Adds a new feedback record.
        """
        query = """
            INSERT INTO feedback
            (
                complaint_id,
                customer_id,
                rating,
                comments,
                feedback_date
            )
            VALUES (%s, %s, %s, %s, %s)
        """

        values = (
            feedback.complaint_id,
            feedback.customer_id,
            feedback.rating,
            feedback.comments,
            feedback.feedback_date
        )

        return self.execute_query(query, values)

    def get_feedback_by_id(self, feedback_id):
        """
        Returns feedback by its ID.
        """
        query = """
            SELECT *
            FROM feedback
            WHERE feedback_id = %s
        """

        result = self.fetch_one(query, (feedback_id,))
        return self._create_feedback(result)

    def get_feedback_by_complaint(self, complaint_id):
        """
        Returns feedback for a specific complaint.
        """
        query = """
            SELECT *
            FROM feedback
            WHERE complaint_id = %s
        """

        result = self.fetch_one(query, (complaint_id,))
        return self._create_feedback(result)

    def get_feedback_by_customer(self, customer_id):
        """
        Returns all feedback submitted by a customer.
        """
        query = """
            SELECT *
            FROM feedback
            WHERE customer_id = %s
            ORDER BY feedback_date DESC
        """

        results = self.fetch_all(query, (customer_id,))

        return [self._create_feedback(row) for row in results]

    def get_all_feedback(self):
        """
        Returns all feedback ordered by newest first.
        """
        query = """
            SELECT *
            FROM feedback
            ORDER BY feedback_date DESC
        """

        results = self.fetch_all(query)

        return [self._create_feedback(row) for row in results]

    def update_feedback(self, feedback):
        """
        Updates a feedback record.
        """
        query = """
            UPDATE feedback
            SET
                rating = %s,
                comments = %s,
                feedback_date = %s
            WHERE feedback_id = %s
        """

        values = (
            feedback.rating,
            feedback.comments,
            feedback.feedback_date,
            feedback.feedback_id
        )

        return self.execute_query(query, values)

    def delete_feedback(self, feedback_id):
        """
        Deletes a feedback record.
        """
        query = """
            DELETE FROM feedback
            WHERE feedback_id = %s
        """

        return self.execute_query(query, (feedback_id,))

    def get_average_rating(self):
        """
        Returns the average customer rating.
        """
        query = """
            SELECT AVG(rating)
            FROM feedback
        """

        result = self.fetch_one(query)

        if result is None or result[0] is None:
            return 0.0

        return round(float(result[0]), 2)

    def get_total_feedback(self):
        """
        Returns the total number of feedback records.
        """
        query = """
            SELECT COUNT(*)
            FROM feedback
        """

        result = self.fetch_one(query)
        return result[0]