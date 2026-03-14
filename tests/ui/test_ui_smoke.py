import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager


@pytest.fixture(scope="class")
def driver():
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--disable-gpu")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    driver.implicitly_wait(10)

    yield driver

    driver.quit()


class TestUISmoke:

    def test_swagger_ui_page_loads(self, driver):
        driver.get("https://fakerestapi.azurewebsites.net/index.html")

        title = driver.title

        assert "Swagger" in title


    def test_swagger_definition_dropdown_present(self, driver):
        driver.get("https://fakerestapi.azurewebsites.net/index.html")

        body = driver.find_element(By.TAG_NAME, "body").text

        assert "Select a definition" in body


    def test_swagger_version_visible(self, driver):
        driver.get("https://fakerestapi.azurewebsites.net/index.html")

        body = driver.find_element(By.TAG_NAME, "body").text

        assert "V1" in body
