from app.models.users_model import FormEditUserModel, FormUserModel
from app.services.user_service import UserService


class UserController:
    def __init__(self, user_service: UserService):
        self.user_service = user_service

    async def get_users(self):
        return await self.user_service.get_all_users()

    async def get_user_by_id(self, user_id:str):
        return await self.user_service.get_user_by_id(user_id)

    async def get_users_pagination(self, page_number=1, page_size=10, search=None, role=None, is_active=None):
        return await self.user_service.get_users_paginated(page_number, page_size, search, role, is_active)

    async def create_user(self, data: FormUserModel):
        return await self.user_service.create_user(data)

    async def edit_user(self, data: FormEditUserModel):
        return await self.user_service.edit_user(data)

    async def delete_user(self, user_id: str):
        return await self.user_service.delete_user(user_id)

    async def get_user_summary(self):
        return await self.user_service.get_user_summary()
