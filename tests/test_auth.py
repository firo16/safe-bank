from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_register():
    response = client.post(
        "/auth/register", 
        json={
            "username":"testuser",
            "email":"test@test.pl",
            "password":"haslo123"
        }
    )

    assert response.status_code == 201


def test_login():
    response = client.post(
        "/auth/login",
        json={
            "username":"testuser",
            "password":"haslo123"
        }
    )

    assert response.status_code == 200

def test_login_bad_password():
    response = client.post(
        "/auth/login",
        json = {
            "username":"testuser",
            "password":"zlehaslo"
        }
    )

    assert response.status_code == 401

def test_delete_user():
    response = client.delete(
        "/delete/user/testuser"
    )

    assert response.status_code == 200
