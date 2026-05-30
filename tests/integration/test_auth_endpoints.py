from __future__ import annotations


def test_register_and_login_user(client) -> None:
    register_response = client.post(
        "/auth/register",
        json={
            "email": "student@example.com",
            "display_name": "Student User",
            "password": "strong-password",
        },
    )

    assert register_response.status_code == 201
    registered_user = register_response.json()
    assert registered_user["email"] == "student@example.com"
    assert registered_user["display_name"] == "Student User"
    assert registered_user["user_id"].startswith("user_")
    assert "password_hash" not in registered_user

    login_response = client.post(
        "/auth/login",
        json={
            "email": "STUDENT@example.com",
            "password": "strong-password",
        },
    )

    assert login_response.status_code == 200
    assert login_response.json() == registered_user


def test_register_rejects_duplicate_email(client) -> None:
    payload = {
        "email": "duplicate@example.com",
        "display_name": "Duplicate User",
        "password": "strong-password",
    }

    assert client.post("/auth/register", json=payload).status_code == 201
    duplicate_response = client.post("/auth/register", json=payload)

    assert duplicate_response.status_code == 409


def test_login_rejects_wrong_password(client) -> None:
    client.post(
        "/auth/register",
        json={
            "email": "login@example.com",
            "display_name": "Login User",
            "password": "strong-password",
        },
    )

    response = client.post(
        "/auth/login",
        json={
            "email": "login@example.com",
            "password": "wrong-password",
        },
    )

    assert response.status_code == 401
