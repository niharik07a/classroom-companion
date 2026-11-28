
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from fastapi.testclient import TestClient

from app.core.security import create_access_token, hash_password
from app.database.session import get_db
from app.main import app


@pytest.fixture
def test_user():
    """Create a fake teacher without inserting anything into PostgreSQL."""
    return SimpleNamespace(
        id=1,
        full_name="Demo Teacher",
        email="teacher@example.com",
        password_hash=hash_password("TestPassword123!"),
        is_active=True,
    )


@pytest.fixture
def db_session(test_user):
    """Provide a mocked database session."""
    db = MagicMock()
    db.scalar.return_value = test_user
    db.get.return_value = test_user
    return db


@pytest.fixture
def client(db_session):
    """Create a test client with the database dependency overridden."""

    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()


def test_login_with_valid_credentials(client):
    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "teacher@example.com",
            "password": "TestPassword123!",
        },
    )

    assert response.status_code == 200

    data = response.json()
    assert data["token_type"] == "bearer"
    assert data["access_token"]


def test_login_with_wrong_password(client):
    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "teacher@example.com",
            "password": "WrongPassword123!",
        },
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid email or password."


def test_profile_without_token_is_rejected(client):
    response = client.get("/api/v1/auth/me")

    assert response.status_code == 401


def test_profile_with_valid_token(client):
    token = create_access_token(subject="1")

    response = client.get(
        "/api/v1/auth/me",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 200

    data = response.json()
    assert data["id"] == 1
    assert data["full_name"] == "Demo Teacher"
    assert data["email"] == "teacher@example.com"
    assert data["is_active"] is True


def test_inactive_user_cannot_access_profile(client, db_session):
    inactive_user = SimpleNamespace(
        id=1,
        full_name="Demo Teacher",
        email="teacher@example.com",
        is_active=False,
    )

    db_session.get.return_value = inactive_user

    token = create_access_token(subject="1")

    response = client.get(
        "/api/v1/auth/me",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 401
