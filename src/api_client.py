import logging

import requests

from src import config

logger = logging.getLogger(__name__)


class ApiClient:
    def __init__(self, base_url: str = config.BASE_URL, timeout: float = config.REQUEST_TIMEOUT):
        self.base_url = base_url
        self.timeout = timeout
        self.session = requests.Session()

    def request(self, method: str, path: str, **kwargs) -> requests.Response:
        url = f"{self.base_url}{path}"
        kwargs.setdefault("timeout", self.timeout)
        response = self.session.request(method, url, **kwargs)
        logger.info("%s %s -> %s", method, url, response.status_code)
        return response