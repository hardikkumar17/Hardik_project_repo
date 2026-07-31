import os


class DatabaseConfig:
    """
    Contains MySQL database configuration.

    Reads from environment variables first so real credentials
    never need to be committed to source control. Falls back to
    local-development defaults if the environment variables are
    not set.

    To use your own credentials, either:
      1. Export environment variables before running the app:
         export DB_HOST=localhost
         export DB_USER=root
         export DB_PASSWORD=your_mysql_password
         export DB_NAME=complaint_management
         export DB_PORT=3306
      2. Or create a `.env` file (and load it with a library like
         python-dotenv) — just make sure `.env` is in .gitignore.
    """

    HOST = os.getenv("DB_HOST", "localhost")

    USER = os.getenv("DB_USER", "root")

    PASSWORD = os.getenv("DB_PASSWORD", "hardik123")

    DATABASE = os.getenv("DB_NAME", "complaint_management")

    PORT = int(os.getenv("DB_PORT", "3306"))
