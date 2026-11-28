
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.security import create_access_token, verify_password
from app.models.user import User
from app.schemas.auth import CurrentUserResponse, LoginRequest, TokenResponse


class AuthenticationError(Exception):
    """Raised when login credentials are invalid."""


def authenticate_user(
    db: Session,
    login_data: LoginRequest,
) -> tuple[User, TokenResponse]:
    """Authenticate a user and issue an access token."""

    statement = select(User).where(
        User.email == str(login_data.email).strip().lower()
    )
    user = db.scalar(statement)

    password = login_data.password.get_secret_value()

    if (
        user is None
        or not user.is_active
        or not user.password_hash
        or not verify_password(password, user.password_hash)
    ):
        raise AuthenticationError("Invalid email or password.")

    access_token = create_access_token(subject=str(user.id))

    return user, TokenResponse(access_token=access_token)


def get_user_response(user: User) -> CurrentUserResponse:
    """Convert a database user into a safe API response."""

    if user.email is None:
        raise ValueError("User does not have an email address.")

    return CurrentUserResponse(
        id=user.id,
        full_name=user.full_name,
        email=user.email,
        is_active=user.is_active,
    )
