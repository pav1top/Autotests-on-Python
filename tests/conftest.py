"""Shared pytest fixtures: API clients and test data factories."""

import pytest
from faker import Faker

from src.clients.posts_client import PostsClient
from src.clients.users_client import UsersClient


@pytest.fixture(scope="session")
def posts_client() -> PostsClient:
    client = PostsClient()
    yield client
    client.close()


@pytest.fixture(scope="session")
def users_client() -> UsersClient:
    client = UsersClient()
    yield client
    client.close()


@pytest.fixture
def post_payload() -> dict:
    """Generate a random payload accepted by ``POST /posts``."""
    fake = Faker()
    return {
        "title": fake.sentence(nb_words=5).rstrip("."),
        "body": fake.text(max_nb_chars=120).strip(),
        "userId": fake.random_int(min=1, max=10),
    }
