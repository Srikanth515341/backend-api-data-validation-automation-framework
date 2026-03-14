import psycopg2
from psycopg2.extras import RealDictCursor

from framework.core.config_loader import ConfigLoader
from framework.core.logger import Logger


class DBClient:
    """
    Reusable PostgreSQL database client for backend data validation.
    """

    def __init__(self):
        self.config = ConfigLoader()
        self.settings = self.config.get_settings()
        self.logger = Logger.get_logger("DBClient")
        self.connection = None

    def connect(self):
        """
        Establish database connection using settings.yaml values.
        """
        db_config = self.settings.get("database", {})

        try:
            self.connection = psycopg2.connect(
                host=db_config.get("host"),
                port=db_config.get("port"),
                database=db_config.get("database"),
                user=db_config.get("user"),
                password=db_config.get("password"),
                cursor_factory=RealDictCursor
            )
            self.logger.info("Database connection established successfully.")
        except Exception as e:
            self.logger.error(f"Failed to connect to database: {e}")
            raise

    def execute_query(self, query, params=None):
        """
        Execute SELECT query and return fetched results.
        """
        try:
            if self.connection is None:
                self.connect()

            with self.connection.cursor() as cursor:
                self.logger.info(f"Executing query: {query} | params: {params}")
                cursor.execute(query, params)
                results = cursor.fetchall()
                return results

        except Exception as e:
            self.logger.error(f"Failed to execute query: {e}")
            raise

    def execute_update(self, query, params=None):
        """
        Execute INSERT / UPDATE / DELETE query.
        """
        try:
            if self.connection is None:
                self.connect()

            with self.connection.cursor() as cursor:
                self.logger.info(f"Executing update: {query} | params: {params}")
                cursor.execute(query, params)
                self.connection.commit()

        except Exception as e:
            if self.connection:
                self.connection.rollback()
            self.logger.error(f"Failed to execute update: {e}")
            raise

    def close_connection(self):
        """
        Close active database connection.
        """
        if self.connection:
            self.connection.close()
            self.connection = None
            self.logger.info("Database connection closed successfully.")
