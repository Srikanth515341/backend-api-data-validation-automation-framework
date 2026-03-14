import requests
from framework.core.config_loader import ConfigLoader
from framework.core.logger import Logger
from framework.core.retry_handler import retry_on_failure


class APIClient:

    def __init__(self):

        self.config = ConfigLoader()
        self.base_url = self.config.get_base_url()
        self.timeout = self.config.get_timeout()

        self.logger = Logger.get_logger("APIClient")

        self.session = requests.Session()

    @retry_on_failure()
    def get(self, endpoint):

        url = f"{self.base_url}{endpoint}"
        self.logger.info(f"GET Request → {url}")

        response = self.session.get(url, timeout=self.timeout)

        self.logger.info(f"Response Status → {response.status_code}")
        return response

    @retry_on_failure()
    def post(self, endpoint, payload):

        url = f"{self.base_url}{endpoint}"
        self.logger.info(f"POST Request → {url}")

        response = self.session.post(url, json=payload, timeout=self.timeout)

        self.logger.info(f"Response Status → {response.status_code}")
        return response

    @retry_on_failure()
    def put(self, endpoint, payload):

        url = f"{self.base_url}{endpoint}"
        self.logger.info(f"PUT Request → {url}")

        response = self.session.put(url, json=payload, timeout=self.timeout)

        self.logger.info(f"Response Status → {response.status_code}")
        return response

    @retry_on_failure()
    def delete(self, endpoint):

        url = f"{self.base_url}{endpoint}"
        self.logger.info(f"DELETE Request → {url}")

        response = self.session.delete(url, timeout=self.timeout)

        self.logger.info(f"Response Status → {response.status_code}")
        return response