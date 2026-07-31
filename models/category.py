class Category:
    """
    Represents a complaint category.
    """

    def __init__(
            self,
            category_id=None,
            category_name="",
            description="",
            created_at=None
    ):

        self.category_id = category_id
        self.category_name = category_name
        self.description = description
        self.created_at = created_at

    def __str__(self):
        """
        Returns a readable string representation of the Category object.
        """

        return (
            f"Category("
            f"id={self.category_id}, "
            f"name='{self.category_name}')"
        )