"""API client for the ``/users`` resource."""

import allure
import requests

from src.clients.base_client import BaseClient


class UsersClient(BaseClient):
    @allure.step("GET /users")
    def get_users(self) -> requests.Response:
        return self.request("GET", "/users")

    @allure.step("GET /users/{user_id}")
    def get_user(self, user_id: int | str) -> requests.Response:
        return self.request("GET", f"/users/{user_id}")

    @allure.step("GET /users/{user_id}/posts")
    def get_user_posts(self, user_id: int) -> requests.Response:
        return self.request("GET", f"/users/{user_id}/posts")
