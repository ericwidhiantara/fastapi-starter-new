from functools import lru_cache

from fastapi import Depends
from pymongo.database import Database

from app.controller.auth_controller import AuthController
from app.controller.chat_controller import ChatController
from app.controller.group_category_controller import GroupCategoryController
from app.controller.user_controller import UserController
from app.database import get_db
from app.repository.chat_repository import ChatRepository
from app.repository.group_category_repository import GroupCategoryRepository
from app.repository.token_blacklist_repository import TokenBlacklistRepository
from app.repository.user_repository import UserRepository
from app.services.auth_service import AuthService
from app.services.chat_service import ChatService
from app.services.group_category_service import GroupCategoryService
from app.services.user_service import UserService


# Repositories
def get_user_repository(db: Database = Depends(get_db)) -> UserRepository:
    return UserRepository(db)

def get_token_blacklist_repository(db: Database = Depends(get_db)) -> TokenBlacklistRepository:
    return TokenBlacklistRepository(db)

def get_group_category_repository(db: Database = Depends(get_db)) -> GroupCategoryRepository:
    return GroupCategoryRepository(db)

def get_chat_repository(db: Database = Depends(get_db)) -> ChatRepository:
    return ChatRepository(db)

# Auth
def get_auth_service(user_repo: UserRepository = Depends(get_user_repository), token_blacklist_repo: TokenBlacklistRepository = Depends(get_token_blacklist_repository)) -> AuthService:
    return AuthService(user_repo, token_blacklist_repo)

def get_auth_controller(auth_service: AuthService = Depends(get_auth_service)) -> AuthController:
    return AuthController(auth_service)

# User
def get_user_service(user_repo: UserRepository = Depends(get_user_repository)) -> UserService:
    return UserService(user_repo)

def get_user_controller(user_service: UserService = Depends(get_user_service)) -> UserController:
    return UserController(user_service)

# Group Category
def get_group_category_service(group_category_repo: GroupCategoryRepository = Depends(get_group_category_repository)) -> GroupCategoryService:
    return GroupCategoryService(group_category_repo)

def get_group_category_controller(group_category_service: GroupCategoryService = Depends(get_group_category_service)) -> GroupCategoryController:
    return GroupCategoryController(group_category_service)

# Chat
def get_chat_service(chat_repo: ChatRepository = Depends(get_chat_repository)) -> ChatService:
    return ChatService(chat_repo)

def get_chat_controller(chat_service: ChatService = Depends(get_chat_service)) -> ChatController:
    return ChatController(chat_service)
