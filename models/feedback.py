class Feedback:
    """
    Represents customer feedback for a resolved complaint.
    """

    def __init__(
            self,
            feedback_id=None,
            complaint_id=None,
            customer_id=None,
            rating=None,
            comments="",
            feedback_date=None
    ):

        self.feedback_id = feedback_id
        self.complaint_id = complaint_id
        self.customer_id = customer_id
        self.rating = rating
        self.comments = comments
        self.feedback_date = feedback_date

    def __str__(self):
        """
        Returns a readable string representation of the Feedback object.
        """

        return (
            f"Feedback("
            f"id={self.feedback_id}, "
            f"complaint_id={self.complaint_id}, "
            f"rating={self.rating})"
        )