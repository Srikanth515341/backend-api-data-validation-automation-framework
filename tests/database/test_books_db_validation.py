import os
import allure
import pytest

from framework.database.db_client import DBClient


@allure.epic("Backend API Automation Framework")
@allure.feature("Database Validation")
@pytest.mark.regression
class TestBooksDBValidation:

    @allure.story("Database connectivity")
    @allure.title("Validate database connection and sample query execution")
    @pytest.mark.skipif(
        os.getenv("RUNNING_IN_DOCKER") == "true",
        reason="Database validation is skipped inside Docker because local PostgreSQL is not accessible from the container."
    )
    def test_database_connection_and_query(self):
        db_client = DBClient()

        try:
            with allure.step("Connect to PostgreSQL database"):
                db_client.connect()

            with allure.step("Execute sample validation query"):
                query = "SELECT 1 AS validation_result;"
                results = db_client.execute_query(query)

            with allure.step("Validate query result is returned correctly"):
                assert results is not None, "Expected query result but got None"
                assert len(results) > 0, "Expected at least one row from query"
                assert results[0]["validation_result"] == 1, \
                    f"Expected validation_result = 1, but got {results[0]['validation_result']}"

        finally:
            with allure.step("Close database connection"):
                db_client.close_connection()
