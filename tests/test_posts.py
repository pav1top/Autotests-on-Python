"""Tests for the ``/posts`` resource of jsonplaceholder."""

import allure
import pytest

from src.schemas.post import Post, PostList

pytestmark = [allure.epic("JSONPlaceholder API"), allure.feature("Posts")]


@allure.story("Get posts")
@allure.title("GET /posts returns 100 posts matching the Post contract")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.smoke
@pytest.mark.positive
def test_get_posts_list(posts_client):
    with allure.step("Send GET /posts"):
        response = posts_client.get_posts()

    with allure.step("Verify status code is 200"):
        assert response.status_code == 200

    with allure.step("Validate every post against the Post schema"):
        posts = PostList.validate_python(response.json())

    with allure.step("Verify the list contains 100 posts"):
        assert len(posts) == 100


@allure.story("Filter posts")
@allure.title("GET /posts?userId=1 returns only posts of that user")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.positive
def test_get_posts_filtered_by_user(posts_client):
    user_id = 1

    with allure.step(f"Send GET /posts?userId={user_id}"):
        response = posts_client.get_posts(params={"userId": user_id})

    with allure.step("Verify status code is 200"):
        assert response.status_code == 200

    with allure.step("Validate response against the Post schema"):
        posts = PostList.validate_python(response.json())

    with allure.step("Verify the result is not empty and belongs to the user"):
        assert posts, "Expected at least one post for userId=1"
        assert {post.user_id for post in posts} == {user_id}


@allure.story("Get post by ID")
@allure.title("GET /posts/{post_id} returns the requested post")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.positive
@pytest.mark.parametrize("post_id", [1, 2, 3])
def test_get_post_by_id_returns_requested_post(posts_client, post_id):
    with allure.step(f"Send GET /posts/{post_id}"):
        response = posts_client.get_post(post_id)

    with allure.step("Verify status code is 200"):
        assert response.status_code == 200

    with allure.step("Validate the response against the Post schema"):
        post = Post.model_validate(response.json())

    with allure.step("Verify the returned post has the requested id"):
        assert post.id == post_id


@allure.story("Get post by ID")
@allure.title("GET /posts/{post_id} with an invalid id returns 404")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.negative
@pytest.mark.parametrize("post_id", [-1, 0, 101, 99999, "abc"])
def test_get_post_with_invalid_id_returns_404(posts_client, post_id):
    with allure.step(f"Send GET /posts/{post_id}"):
        response = posts_client.get_post(post_id)

    with allure.step("Verify status code is 404"):
        assert response.status_code == 404

    with allure.step("Verify the response body is an empty object"):
        assert response.json() == {}


@allure.story("Create post")
@allure.title("POST /posts creates a post and echoes the sent fields")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.smoke
@pytest.mark.positive
def test_create_post(posts_client, post_payload):
    with allure.step("Send POST /posts with a random payload"):
        response = posts_client.create_post(post_payload)

    with allure.step("Verify status code is 201"):
        assert response.status_code == 201

    with allure.step("Validate the created post against the Post schema"):
        created = Post.model_validate(response.json())

    with allure.step("Verify the created post echoes the sent fields"):
        assert created.title == post_payload["title"]
        assert created.body == post_payload["body"]
        assert created.user_id == post_payload["userId"]


@allure.story("Update post")
@allure.title("PUT /posts/1 fully replaces the post")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.positive
def test_update_post_put(posts_client, post_payload):
    post_id = 1
    payload = {"id": post_id, **post_payload}

    with allure.step(f"Send PUT /posts/{post_id} with a full payload"):
        response = posts_client.update_post(post_id, payload)

    with allure.step("Verify status code is 200"):
        assert response.status_code == 200

    with allure.step("Validate the updated post against the Post schema"):
        updated = Post.model_validate(response.json())

    with allure.step("Verify the title was replaced"):
        assert updated.title == payload["title"]


@allure.story("Update post")
@allure.title("PATCH /posts/1 partially updates the post")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.positive
def test_patch_post(posts_client):
    post_id = 1
    new_title = "patched title"

    with allure.step(f"Send PATCH /posts/{post_id} with a new title"):
        response = posts_client.patch_post(post_id, {"title": new_title})

    with allure.step("Verify status code is 200"):
        assert response.status_code == 200

    with allure.step("Validate the patched post against the Post schema"):
        patched = Post.model_validate(response.json())

    with allure.step("Verify the title was updated and the rest of the post is intact"):
        assert patched.id == post_id
        assert patched.title == new_title
        assert patched.body


@allure.story("Delete post")
@allure.title("DELETE /posts/1 returns 200 with an empty body")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.positive
def test_delete_post(posts_client):
    with allure.step("Send DELETE /posts/1"):
        response = posts_client.delete_post(1)

    with allure.step("Verify status code is 200"):
        assert response.status_code == 200

    with allure.step("Verify the response body is an empty object"):
        assert response.json() == {}
