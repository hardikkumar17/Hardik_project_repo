from dao.base_dao import BaseDAO
from models.category import Category


class CategoryDAO(BaseDAO):
    """
    Handles all database operations related to the categories table.
    """

    def __init__(self):
        super().__init__()

    def _create_category(self, row):
        """
        Converts a database row into a Category object.
        """
        if row is None:
            return None

        return Category(
            category_id=row[0],
            category_name=row[1],
            description=row[2],
            created_at=row[3]
        )

    def add_category(self, category):
        """
        Adds a new category.
        """
        query = """
            INSERT INTO categories
            (
                category_name,
                description,
                created_at
            )
            VALUES (%s, %s, %s)
        """

        values = (
            category.category_name,
            category.description,
            category.created_at
        )

        return self.execute_query(query, values)

    def get_category_by_id(self, category_id):
        """
        Returns a category by its ID.
        """
        query = """
            SELECT *
            FROM categories
            WHERE category_id = %s
        """

        result = self.fetch_one(query, (category_id,))
        return self._create_category(result)

    def get_category_by_name(self, category_name):
        """
        Returns a category by its name.
        """
        query = """
            SELECT *
            FROM categories
            WHERE category_name = %s
        """

        result = self.fetch_one(query, (category_name,))
        return self._create_category(result)

    def get_all_categories(self):
        """
        Returns all categories ordered alphabetically.
        """
        query = """
            SELECT *
            FROM categories
            ORDER BY category_id ASC
        """

        results = self.fetch_all(query)

        return [self._create_category(row) for row in results]

    def update_category(self, category):
        """
        Updates category information.
        """
        query = """
            UPDATE categories
            SET
                category_name = %s,
                description = %s
            WHERE category_id = %s
        """

        values = (
            category.category_name,
            category.description,
            category.category_id
        )

        return self.execute_query(query, values)

    def delete_category(self, category_id):
        """
        Deletes a category.
        """
        query = """
            DELETE FROM categories
            WHERE category_id = %s
        """

        return self.execute_query(query, (category_id,))

    def is_category_in_use(self, category_id):
        """
        Returns True if the category is assigned to any complaint.
        """
        query = """
            SELECT COUNT(*)
            FROM complaints
            WHERE category_id = %s
        """

        result = self.fetch_one(query, (category_id,))
        return result[0] > 0

    def get_total_categories(self):
        """
        Returns the total number of categories.
        """
        query = """
            SELECT COUNT(*)
            FROM categories
        """

        result = self.fetch_one(query)
        return result[0]