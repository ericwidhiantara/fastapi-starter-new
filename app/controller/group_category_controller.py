
from app.models.group_categories_model import (
    FormEditGroupCategoryModel,
    FormGroupCategoryModel,
)
from app.services.group_category_service import GroupCategoryService


class GroupCategoryController:
    def __init__(self, group_category_service: GroupCategoryService):
        self.group_category_service = group_category_service

    async def get_all_group_categories(self):
        return await self.group_category_service.get_all_group_categories()

    async def get_group_categories(self):
        return await self.group_category_service.get_all_group_categories()

    async def get_group_category_by_id(self, group_category_id:str):
        return await self.group_category_service.get_group_category_by_id(group_category_id)

    async def get_group_categories_pagination(self, page_number=1, page_size=10, search=None):
        return await self.group_category_service.get_group_categories_paginated(page_number, page_size, search)

    async def create_group_category(self, data: FormGroupCategoryModel):
        return await self.group_category_service.create_group_category(data)

    async def edit_group_category(self, data: FormEditGroupCategoryModel):
        return await self.group_category_service.edit_group_category(data)

    async def delete_group_category(self, group_category_id: str):
        return await self.group_category_service.delete_group_category(group_category_id)
