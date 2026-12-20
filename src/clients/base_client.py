"""Base HTTP client built on top of ``requests.Session``."""

import json
from typing import Any

import allure
import requests

from src.config import BASE_URL, DEFAULT_TIMEOUT

REQUEST_ATTACHMENT_NAME = "Request"
RESPONSE_ATTACHMENT_NAME = "Response"
JSON_INDENT = 2


class BaseClient:
    """Thin wrapper around ``requests.Session`` with Allure reporting.

    Handles URL joining, the default timeout, shared headers and attaches
    every request/response pair to the Allure report.
    """

    def __init__(self, base_url: str = BASE_URL, timeout: int = DEFAULT_TIMEOUT) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({"Accept": "application/json"})

    def request(self, method: str, endpoint: str, **kwargs: Any) -> requests.Response:
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        kwargs.setdefault("timeout", self.timeout)

        payload = {
            "method": method.upper(),
            "url": url,
            "params": kwargs.get("params"),
            "body": kwargs.get("json"),
        }

        with allure.step(f"{method.upper()} {url}"):
            self._attach_request(payload)
            response = self.session.request(method, url, **kwargs)
            self._attach_response(response)

        return response

    def close(self) -> None:
        self.session.close()

    @staticmethod
    def _attach_request(payload: dict[str, Any]) -> None:
        allure.attach(
            _dump(payload),
            name=REQUEST_ATTACHMENT_NAME,
            attachment_type=allure.attachment_type.JSON,
        )

    @staticmethod
    def _attach_response(response: requests.Response) -> None:
        try:
            body = _dump(response.json())
        except ValueError:
            allure.attach(
                response.text,
                name=RESPONSE_ATTACHMENT_NAME,
                attachment_type=allure.attachment_type.TEXT,
            )
            return

        allure.attach(
            body,
            name=RESPONSE_ATTACHMENT_NAME,
            attachment_type=allure.attachment_type.JSON,
        )


def _dump(data: Any) -> str:
    return json.dumps(data, indent=JSON_INDENT, ensure_ascii=False)
