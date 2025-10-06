from fastapi import Depends, status
from fastapi.security import OAuth2PasswordBearer

from app.dependencies import get_auth_service
from app.handler.http_handler import CustomHttpException
from app.models.users_model import SystemUser
from app.services.auth_service import AuthService

reuseable_oauth = OAuth2PasswordBearer(
    tokenUrl="/login/swagger",
    scheme_name="JWT",
    auto_error=False  # This will return None if no token is provided, then we can return custom exception
)


async def get_current_user(token: str = Depends(reuseable_oauth), auth_service: AuthService = Depends(get_auth_service)) -> SystemUser:
    if auth_service.token_blacklist_repo.is_token_blacklisted(token):
        raise CustomHttpException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            message="Token has been revoked"
        )
    return await auth_service.get_current_user(token)
