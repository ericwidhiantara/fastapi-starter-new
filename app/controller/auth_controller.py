from fastapi import Body, Depends

from app.models.users_model import FormUserModel, LoginForm
from app.services.auth_service import AuthService


class AuthController:
    def __init__(self, auth_service: AuthService):
        self.auth_service = auth_service

    async def register(self, data: FormUserModel):
        return await self.auth_service.register_user(data)

    async def login(self, form_data: LoginForm = Depends()):
        return await self.auth_service.login_user(form_data)

    async def logout(self, token: str):
        return await self.auth_service.logout_user(token)

    async def refresh(self, refresh_token: str = Body(..., embed=True)):
        return await self.auth_service.refresh_token(refresh_token)
