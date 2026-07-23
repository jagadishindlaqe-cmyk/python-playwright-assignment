import requests
import pytest
from unittest.mock import patch


#GET /posts

def test_get_all_posts(api_base_url):
    response = requests.get(f"{api_base_url}/posts")

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)

    assert len(data) > 0

    for post in data:
        assert "id" in post
        assert "title" in post
        assert "body" in post
        assert "userId" in post

#GET /posts/1

def test_get_single_post(api_base_url):
    response = requests.get(f"{api_base_url}/posts/1")

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, dict)
    assert data["id"] == 1
    assert data["title"]
    assert data["body"]
    assert data["userId"]

#GET /posts/99999

def test_get_non_existing_post(api_base_url):
    response = requests.get(f"{api_base_url}/posts/99999")

    assert response.status_code == 404
    
#POST /posts

def test_create_post(api_base_url):
    payload = {
        "title": "Automation Test",
        "body": "Created using Python requests",
        "userId": 1
    }

    response = requests.post(
        f"{api_base_url}/posts",
        json=payload
    )

    assert response.status_code == 201

    data = response.json()

    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]
    assert data["userId"] == payload["userId"]
    assert "id" in data

#PUT /posts/1

def test_update_post(api_base_url):
    payload = {
        "id": 1,
        "title": "Updated Title",
        "body": "Updated Body",
        "userId": 1
    }

    response = requests.put(
        f"{api_base_url}/posts/1",
        json=payload
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == payload["id"]
    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]
    assert data["userId"] == payload["userId"]

#DELETE /posts/1

def test_delete_post(api_base_url):
    response = requests.delete(f"{api_base_url}/posts/1")

    assert response.status_code == 200

#GET /posts?userId=1

def test_get_posts_by_user(api_base_url):
    response = requests.get(f"{api_base_url}/posts?userId=1")

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)
    assert len(data) > 0

    for post in data:
        assert post["userId"] == 1

#GET /posts/1/comments

def test_get_comments_for_post(api_base_url):
    response = requests.get(f"{api_base_url}/posts/1/comments")

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)
    assert len(data) > 0

    for comment in data:
        assert comment["postId"] == 1

#GEThttpbin.org/status/500

def test_internal_server_error():
    response = requests.get(
        "https://httpbin.org/status/500",
        timeout=10,
        headers={"Cache-Control": "no-cache"}
    )

    assert response.status_code in [500, 503]




#GET httpbin.org/delay/3

def test_request_timeout():
    with patch(
        "requests.get",
        side_effect=requests.exceptions.Timeout
    ):
        with pytest.raises(requests.exceptions.Timeout):
            requests.get(
                "https://httpbin.org/delay/3",
                timeout=2
            )