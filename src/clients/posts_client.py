"""API client for the ``/posts`` resource."""

from typing import Any

import allure
import requests

from src.clients.base_client import BaseClient


class PostsClient(BaseClient):
    @allure.step("GET /posts")
    def get_posts(self, params: dict[str, Any] | None = None) -> requests.Response:
        return self.request("GET", "/posts", params=params)

    @allure.step("GET /posts/{post_id}")
    def get_post(self, post_id: int | str) -> requests.Response:
        return self.request("GET", f"/posts/{post_id}")

    @allure.step("POST /posts")
    def create_post(self, payload: dict[str, Any]) -> requests.Response:
        return self.request("POST", "/posts", json=payload)

    @allure.step("PUT /posts/{post_id}")
    def update_post(self, post_id: int, payload: dict[str, Any]) -> requests.Response:
        return self.request("PUT", f"/posts/{post_id}", json=payload)

    @allure.step("PATCH /posts/{post_id}")
    def patch_post(self, post_id: int, payload: dict[str, Any]) -> requests.Response:
        return self.request("PATCH", f"/posts/{post_id}", json=payload)

    @allure.step("DELETE /posts/{post_id}")
    def delete_post(self, post_id: int) -> requests.Response:
        return self.request("DELETE", f"/posts/{post_id}")
