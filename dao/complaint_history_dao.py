from dao.base_dao import BaseDAO
from models.complaint_history import ComplaintHistory


class ComplaintHistoryDAO(BaseDAO):
    """
    Handles all database operations related to the complaint_history table.
    """

    def __init__(self):
        super().__init__()

    def _create_history(self, row):
        """
        Converts a database row into a ComplaintHistory object.
        """
        if row is None:
            return None

        return ComplaintHistory(
            history_id=row[0],
            complaint_id=row[1],
            status=row[2],
            remarks=row[3],
            updated_by=row[4],
            updated_at=row[5]
        )

    def add_history(self, history):
        """
        Adds a new complaint history record.
        """
        query = """
            INSERT INTO complaint_history
            (
                complaint_id,
                status,
                remarks,
                updated_by,
                updated_at
            )
            VALUES (%s, %s, %s, %s, %s)
        """

        values = (
            history.complaint_id,
            history.status,
            history.remarks,
            history.updated_by,
            history.updated_at
        )

        return self.execute_query(query, values)

    def get_history_by_id(self, history_id):
        """
        Returns a history record by its ID.
        """
        query = """
            SELECT *
            FROM complaint_history
            WHERE history_id = %s
        """

        result = self.fetch_one(query, (history_id,))
        return self._create_history(result)

    def get_history_by_complaint(self, complaint_id):
        """
        Returns all history records for a complaint.
        """
        query = """
            SELECT *
            FROM complaint_history
            WHERE complaint_id = %s
            ORDER BY updated_at ASC
        """

        results = self.fetch_all(query, (complaint_id,))
        return [self._create_history(row) for row in results]

    def get_all_history(self):
        """
        Returns all complaint history records.
        """
        query = """
            SELECT *
            FROM complaint_history
            ORDER BY updated_at DESC
        """

        results = self.fetch_all(query)
        return [self._create_history(row) for row in results]

    def delete_history(self, history_id):
        """
        Deletes a history record.
        This should rarely be used because history is intended
        to be an audit trail.
        """
        query = """
            DELETE FROM complaint_history
            WHERE history_id = %s
        """

        return self.execute_query(query, (history_id,))

    def get_latest_history(self, complaint_id):
        """
        Returns the most recent history record for a complaint.
        """
        query = """
            SELECT *
            FROM complaint_history
            WHERE complaint_id = %s
            ORDER BY updated_at DESC
            LIMIT 1
        """

        result = self.fetch_one(query, (complaint_id,))
        return self._create_history(result)

    def get_total_history(self):
        """
        Returns the total number of complaint history records.
        """
        query = """
            SELECT COUNT(*)
            FROM complaint_history
        """

        result = self.fetch_one(query)
        return result[0]