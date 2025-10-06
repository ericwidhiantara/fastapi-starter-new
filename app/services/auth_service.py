import uuid
from datetime import datetime
from typing import Any, Dict

from fastapi import Depends, HTTPException, status
from jose import JWTError, jwt
from pydantic import ValidationError

from app.handler.http_handler import CustomHttpException
from app.models.schemas import TokenSchema
from app.models.users_model import (
    FormUserModel,
    LoginForm,
    SystemUser,
    TokenPayload,
)
from app.repository.token_blacklist_repository import TokenBlacklistRepository
from app.repository.user_repository import UserRepository
from app.utils.utils import (
    ALGORITHM,
    JWT_REFRESH_SECRET_KEY,
    JWT_SECRET_KEY,
    create_access_token,
    create_refresh_token,
    get_hashed_password,
    verify_password,
)


class AuthService:
    def __init__(self, user_repo: UserRepository, token_blacklist_repo: TokenBlacklistRepository):
        self.user_repo = user_repo
        self.token_blacklist_repo = token_blacklist_repo

    async def blacklist_token(self, token: str, expires_at: int):
        self.token_blacklist_repo.add_to_blacklist(token, expires_at)

    async def register_user(self, data: FormUserModel) -> Dict[str, Any]:
        if self.user_repo.find_one({"email": data.email}):
            raise CustomHttpException(
                status_code=status.HTTP_400_BAD_REQUEST,
                message="User with this email already exists"
            )

        user_id = str(uuid.uuid4())
        user = {
            "id": user_id,
            "full_name": data.full_name,
            "email": data.email,
            "role": data.role.value,
            "is_active": data.is_active,
            "password": get_hashed_password(data.password),
            "created_at": int(datetime.now().timestamp()),
            "updated_at": int(datetime.now().timestamp()),
        }

        self.user_repo.insert_one(user)
        return self.user_repo.find_one({"id": user_id})

    async def login_user(self, form_data: LoginForm) -> TokenSchema:
        user = self.user_repo.find_one({"email": form_data.email})
        if user is None or not verify_password(form_data.password, user['password']):
            raise CustomHttpException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                message="Incorrect email or password"
            )

        self.user_repo.update_one(
            {"email": form_data.email},
            {"$set": {"last_login_at": int(datetime.now().timestamp())}}
        )

        return TokenSchema(
            access_token=create_access_token(dict(user), user["email"]),
            refresh_token=create_refresh_token(dict(user), user['email']),
            token_type="Bearer",
        )

    async def logout_user(self, token: str):
        try:
            payload = jwt.decode(token, JWT_SECRET_KEY, algorithms=[ALGORITHM])
            token_data = TokenPayload(**payload)
            self.token_blacklist_repo.add_to_blacklist(token, token_data.exp)
        except (JWTError, ValidationError):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token"
            )

    async def refresh_token(self, refresh_token: str) -> TokenSchema:
        try:
            payload = jwt.decode(refresh_token, JWT_REFRESH_SECRET_KEY, algorithms=[ALGORITHM])
            token_data = TokenPayload(**payload)
        except (JWTError, ValidationError):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid refresh token"
            )

        user = self.user_repo.find_one({"email": token_data.sub})
        if user is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid refresh token"
            )

        return TokenSchema(
            access_token=create_access_token(dict(user), user["email"]),
            refresh_token=create_refresh_token(dict(user), user['email']),
            token_type="Bearer",
        )

    async def get_current_user(self, token: str) -> SystemUser:
        if token is None:
            raise CustomHttpException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                message="Not authenticated"
            )
        try:
            if self.token_blacklist_repo.is_token_blacklisted(token):
                raise CustomHttpException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    message="Token has been blacklisted"
                )
            
            payload = jwt.decode(
                token, JWT_SECRET_KEY, algorithms=[ALGORITHM]
            )
            token_data = TokenPayload(**payload)

            if datetime.fromtimestamp(token_data.exp) < datetime.now():
                raise CustomHttpException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    message="Token expired"
                )

        except (jwt.JWTError, ValidationError):
            raise CustomHttpException(
                status_code=status.HTTP_403_FORBIDDEN,
                message="Could not validate credentials"
            )

        user = self.user_repo.find_one({"email": token_data.sub})

        if user is None:
            raise CustomHttpException(
                status_code=status.HTTP_404_NOT_FOUND,
                message="Could not find user"
            )

        return SystemUser(**user)


def get_auth_service(auth_service: AuthService = Depends()):
    return auth_service
