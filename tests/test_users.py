"""Tests for the ``/users`` resource of jsonplaceholder."""

import allure
import pytest

from src.schemas.post import PostList
from src.schemas.user import User, UserList

pytestmark = [allure.epic("JSONPlaceholder API"), allure.feature("Users")]


@allure.story("Get users")
@allure.title("GET /users returns 10 users matching the User contract")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.smoke
@pytest.mark.positive
def test_get_users_list(users_client):
    with allure.step("Send GET /users"):
        response = users_client.get_users()

    with allure.step("Verify status code is 200"):
        assert response.status_code == 200

    with allure.step("Validate every user against the User schema"):
        users = UserList.validate_python(response.json())

    with allure.step("Verify the list contains 10 users with valid emails"):
        assert len(users) == 10
        assert all("@" in user.email for user in users)


@allure.story("Get user by ID")
@allure.title("GET /users/{user_id} returns the requested user")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.positive
@pytest.mark.parametrize("user_id", [1, 2, 5])
def test_get_user_by_id(users_client, user_id):
    with allure.step(f"Send GET /users/{user_id}"):
        response = users_client.get_user(user_id)

    with allure.step("Verify status code is 200"):
        assert response.status_code == 200

    with allure.step("Validate the response against the User schema"):
        user = User.model_validate(response.json())

    with allure.step("Verify the returned user has the requested id"):
        assert user.id == user_id


@allure.story("Get user by ID")
@allure.title("GET /users/{user_id} for a missing user returns 404")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.negative
@pytest.mark.parametrize("user_id", [11, 99999, -1])
def test_get_nonexistent_user_returns_404(users_client, user_id):
    with allure.step(f"Send GET /users/{user_id}"):
        response = users_client.get_user(user_id)

    with allure.step("Verify status code is 404"):
        assert response.status_code == 404

    with allure.step("Verify the response body is an empty object"):
        assert response.json() == {}


@allure.story("Get user posts")
@allure.title("GET /users/1/posts returns only posts of that user")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.smoke
@pytest.mark.positive
def test_get_user_posts(users_client):
    user_id = 1

    with allure.step(f"Send GET /users/{user_id}/posts"):
        response = users_client.get_user_posts(user_id)

    with allure.step("Verify status code is 200"):
        assert response.status_code == 200

    with allure.step("Validate every post against the Post schema"):
        posts = PostList.validate_python(response.json())

    with allure.step("Verify the posts belong to the requested user"):
        assert posts, "Expected at least one post for user 1"
        assert {post.user_id for post in posts} == {user_id}
