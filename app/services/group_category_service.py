import uuid
from datetime import datetime
from typing import Any, Dict, List, Optional

from fastapi import status

from app.handler.http_handler import CustomHttpException
from app.models.group_categories_model import (
    FormEditGroupCategoryModel,
    FormGroupCategoryModel,
)
from app.repository.group_category_repository import GroupCategoryRepository


class GroupCategoryService:
    def __init__(self, group_category_repo: GroupCategoryRepository):
        self.group_category_repo = group_category_repo

    async def get_all_group_categories(self) -> List[Dict[str, Any]]:
        group_categories = self.group_category_repo.find()
        return [group_category for group_category in group_categories]

    async def get_group_category_by_id(self, group_category_id:str):
        item = self.group_category_repo.find_one({"id": group_category_id})
        if not item:
            raise CustomHttpException(
                status_code=status.HTTP_404_NOT_FOUND,
                message="GroupCategory not found"
            )
        return item

    async def get_group_categories_paginated(self, page_number: int, page_size: int, search: Optional[str]) -> Dict[str, Any]:
        skip = (page_number - 1) * page_size
        
        query = {}
        if search:
            query['$or'] = [
                {'name': {'$regex': search, '$options': 'i'}},
            ]

        group_categories = self.group_category_repo.find(
            query=query,
            skip=skip,
            limit=page_size,
            sort_field='created_at',
            sort_order=-1
        )

        items = []
        for group_category in group_categories:
            group_category.pop("_id")
            items.append(group_category)

        total_group_categories = self.group_category_repo.count_documents(query)

        total_pages = (total_group_categories + page_size - 1) // page_size

        return {
            "page_number": page_number,
            "page_size": page_size,
            "total": total_group_categories,
            "total_pages": total_pages,
            "data": items
        }

    async def create_group_category(self, data: FormGroupCategoryModel) -> Dict[str, Any]:
        if self.group_category_repo.find_one({"name": data.name}):
            raise CustomHttpException(
                status_code=status.HTTP_400_BAD_REQUEST,
                message="Group category name already exists"
            )

        group_category = {
            "id": str(uuid.uuid4()),
            "name": data.name,
            "description": data.description,
            "total_group_count": 0,
            "created_at": int(datetime.now().timestamp()),
            "updated_at": int(datetime.now().timestamp()),
        }
        self.group_category_repo.insert_one(group_category)
        return group_category

    async def edit_group_category(self, data: FormEditGroupCategoryModel) -> Dict[str, Any]:
        item = self.group_category_repo.find_one({"id": data.id})
        if not item:
            raise CustomHttpException(
                status_code=status.HTTP_404_NOT_FOUND,
                message="Group Category not found"
            )

        group_category_update = {
            "name": data.name if data.name else item["name"],
            "description": data.description if data.description else item["description"],
            "total_group_count": item["total_group_count"],
            "created_at": int(datetime.now().timestamp()),
            "updated_at": int(datetime.now().timestamp()),
        }

        self.group_category_repo.update_one({"id": data.id}, {"$set": group_category_update})
        updated = self.group_category_repo.find_one({"id": data.id})
        return updated

    async def delete_group_category(self, group_category_id: str):
        item = self.group_category_repo.find_one({"id": group_category_id})
        if not item:
            raise CustomHttpException(
                status_code=status.HTTP_404_NOT_FOUND,
                message="Group Category not found"
            )
        self.group_category_repo.delete_one({"id": group_category_id})
        return None
