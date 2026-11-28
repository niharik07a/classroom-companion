
from pydantic import BaseModel, ConfigDict, EmailStr, Field, SecretStr


class LoginRequest(BaseModel):
    """Validate email and password submitted during login."""

    model_config = ConfigDict(str_strip_whitespace=True)

    email: EmailStr
    password: SecretStr = Field(
        min_length=1,
        max_length=128,
    )


class TokenResponse(BaseModel):
    """Return the JWT access token to the client."""

    access_token: str
    token_type: str = "bearer"


class CurrentUserResponse(BaseModel):
    """Expose safe, non-sensitive authenticated user information."""

    id: int
    full_name: str
    email: EmailStr
    is_active: bool
