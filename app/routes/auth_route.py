from typing import cast

from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from pydantic import EmailStr

from app.controller.auth_controller import AuthController
from app.dependencies import get_auth_controller
from app.models.schemas import BaseResp, Meta, TokenSchema
from app.models.users_model import (
    FormUserModel,
    LoginForm,
    SystemUser,
    UserModel,
)
from app.utils.deps import reuseable_oauth

router = APIRouter()


@router.post("/register", summary="Register a new user", response_model=BaseResp[SystemUser])
async def register(data: FormUserModel = Depends(), auth_controller: "AuthController" = Depends(get_auth_controller)):
    result = await auth_controller.register(data)
    return BaseResp[UserModel](meta=Meta(message="Registration successful."), data=result)


@router.post('/login/swagger', summary="Create access and refresh tokens for user (for Swagger UI)",
             response_model=TokenSchema, tags=["Auth"], include_in_schema=False)
async def login_for_swagger(form_data: OAuth2PasswordRequestForm = Depends(),
                          auth_controller: "AuthController" = Depends(get_auth_controller)):
    """
    This endpoint is specifically for the Swagger UI's 'Authorize' button.
    It returns a flat token structure.
    """
    result = await auth_controller.login(LoginForm(email=cast(EmailStr, form_data.username), password=form_data.password))
    return result


@router.post("/login", summary="Login to get access token", response_model=BaseResp[TokenSchema])
async def login(form_data: LoginForm = Depends(), auth_controller: AuthController = Depends(get_auth_controller)):
    """
    This endpoint is used to log in a user and return access and refresh tokens.
    """
    result = await auth_controller.login(form_data)
    return BaseResp[TokenSchema](meta=Meta(message="Login successful."), data=result)


@router.post("/logout", summary="Logout and invalidate token", response_model=BaseResp)
async def logout(token: str = Depends(reuseable_oauth), auth_controller: AuthController = Depends(get_auth_controller)):
    """
    This endpoint allows a logged-in user to invalidate their current session.
    The client should discard the access token after calling this endpoint.
    """
    await auth_controller.logout(token)
    return BaseResp(meta=Meta(message="Logout successful."))


@router.post('/refresh', summary="Refresh access token", response_model=BaseResp[TokenSchema])
async def refresh_token(auth_controller: AuthController = Depends(get_auth_controller)):
    """
    This endpoint is used to refresh the access token using the refresh token.
    """
    result = await auth_controller.refresh()
    return BaseResp[TokenSchema](meta=Meta(message="Token refreshed successfully."), data=result)
