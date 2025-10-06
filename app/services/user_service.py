import uuid
from datetime import datetime, timedelta
from typing import Any, Dict, List, Optional

from fastapi import status

from app.handler.http_handler import CustomHttpException
from app.models.roles_model import RoleEnum
from app.models.schemas import UserSummaryModel
from app.models.users_model import FormEditUserModel, FormUserModel
from app.repository.user_repository import UserRepository
from app.utils.utils import get_hashed_password


class UserService:
    def __init__(self, user_repo: UserRepository):
        self.user_repo = user_repo

    async def get_all_users(self) -> List[Dict[str, Any]]:
        users = self.user_repo.find()
        return [user for user in users]

    async def get_user_by_id(self, user_id:str):
        item = self.user_repo.find_one({"id": user_id})
        if not item:
            raise CustomHttpException(
                status_code=status.HTTP_404_NOT_FOUND,
                message="User not found"
            )
        return item

    async def get_users_paginated(self, page_number: int, page_size: int, search: Optional[str], role: Optional[RoleEnum], is_active: Optional[bool]) -> Dict[str, Any]:
        skip = (page_number - 1) * page_size
        
        query = {}
        if search:
            query['$or'] = [
                {'full_name': {'$regex': search, '$options': 'i'}},
                {'email': {'$regex': search, '$options': 'i'}}
            ]
        
        if role:
            query['role'] = role.value
            
        if is_active is not None:
            query['is_active'] = is_active

        users = self.user_repo.find(
            query=query,
            skip=skip,
            limit=page_size,
            sort_field='created_at',
            sort_order=-1
        )

        items = []
        for user in users:
            user.pop("_id")
            items.append(user)

        total_users = self.user_repo.count_documents(query)

        total_pages = (total_users + page_size - 1) // page_size

        return {
            "page_number": page_number,
            "page_size": page_size,
            "total": total_users,
            "total_pages": total_pages,
            "users": items
        }

    async def create_user(self, data: FormUserModel) -> Dict[str, Any]:
        if self.user_repo.find_one({"email": data.email}):
            raise CustomHttpException(
                status_code=status.HTTP_400_BAD_REQUEST,
                message="Email already exists"
            )

        user = {
            "id": str(uuid.uuid4()),
            "full_name": data.full_name,
            "email": data.email,
            "role": data.role.value,
            "is_active": data.is_active,
            "password": get_hashed_password(data.password),
            "created_at": int(datetime.now().timestamp()),
            "updated_at": int(datetime.now().timestamp()),
        }
        self.user_repo.insert_one(user)
        return user

    async def edit_user(self, data: FormEditUserModel) -> Dict[str, Any]:
        item = self.user_repo.find_one({"id": data.id})
        if not item:
            raise CustomHttpException(
                status_code=status.HTTP_404_NOT_FOUND,
                message="User not found"
            )

        if data.email and data.email != item["email"]:
            if self.user_repo.find_one({"email": data.email}):
                raise CustomHttpException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    message="Email already exists"
                )

        user_update = {
            "full_name": data.full_name if data.full_name else item["full_name"],
            "email": data.email if data.email else item["email"],
            "role": data.role.value if data.role else item["role"],
            "is_active": data.is_active if data.is_active is not None else item["is_active"],
            "updated_at": int(datetime.now().timestamp()),
        }

        if data.password:
            user_update["password"] = get_hashed_password(data.password)

        self.user_repo.update_one({"id": data.id}, {"$set": user_update})
        updated = self.user_repo.find_one({"id": data.id})
        return updated

    async def delete_user(self, user_id: str):
        item = self.user_repo.find_one({"id": user_id})
        if not item:
            raise CustomHttpException(
                status_code=status.HTTP_404_NOT_FOUND,
                message="User not found"
            )
        self.user_repo.delete_one({"id": user_id})
        return None

    async def get_user_summary(self) -> UserSummaryModel:
        total_users = self.user_repo.count_documents({})

        # Consider users active if they logged in within the last 15 minutes
        fifteen_minutes_ago = datetime.now() - timedelta(minutes=15)
        active_sessions = self.user_repo.count_documents(
            {"last_login_at": {"$gte": int(fifteen_minutes_ago.timestamp())}}
        )

        admins = self.user_repo.count_documents({"role": "admin"})

        return UserSummaryModel(
            total_users=total_users,
            active_sessions=active_sessions,
            admins=admins
        )
