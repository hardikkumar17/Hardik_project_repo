from config.constants import Status


class ComplaintHistory:
    """
    Represents a history record for a complaint.
    """

    def __init__(
            self,
            history_id=None,
            complaint_id=None,
            status=Status.SUBMITTED,
            remarks="",
            updated_by=None,
            updated_at=None
    ):

        self.history_id = history_id
        self.complaint_id = complaint_id
        self.status = status
        self.remarks = remarks
        self.updated_by = updated_by
        self.updated_at = updated_at

    def __str__(self):
        """
        Returns a readable string representation of the ComplaintHistory object.
        """

        return (
            f"ComplaintHistory("
            f"id={self.history_id}, "
            f"complaint_id={self.complaint_id}, "
            f"status='{self.status}')"
        )