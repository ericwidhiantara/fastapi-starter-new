from typing import List, Optional

from fastapi import Form
from pydantic import BaseModel, EmailStr

from app.models.roles_model import RoleEnum


class LoginForm:
    def __init__(
            self,
            email: EmailStr = Form(..., description="user email"),
            password: str = Form(..., description="user password"),
    ):
        self.email = email
        self.password = password

class FormUserModel:

    def __init__(
            self,
            full_name: str = Form(..., description="user full name"),
            email: EmailStr = Form(..., description="user email"),
            password: str = Form(..., min_length=6, max_length=24, description="user password"),
            role: RoleEnum = Form(..., description="user role"),
            is_active: bool = Form(True, description="user is active"),
    ):
        self.full_name = full_name
        self.email = email
        self.password = password
        self.role = role
        self.is_active = is_active

class FormEditUserModel:

    def __init__(
            self,
            id: str = Form(..., description="user id"),
            full_name: str = Form(..., description="user full name"),
            email: EmailStr = Form(..., description="user email"),
            role: Optional[RoleEnum] = Form(None, description="user role"),
            is_active: Optional[bool] = Form(None, description="user is active"),
            password: Optional[str] = Form(None, description="user new password")
    ):
        self.id = id
        self.full_name = full_name
        self.email = email
        self.role = role
        self.is_active = is_active
        self.password = password


class UserModel(BaseModel):
    id: str
    email: str
    full_name: str
    role: RoleEnum
    is_active: bool = True
    created_at: int
    updated_at: int
    last_login_at: Optional[int] = None

class SystemUser(UserModel):
    password: str


class TokenPayload(BaseModel):
    sub: str = None
    exp: int = None
    user: UserModel = None


class UserPaginationModel(BaseModel):
    page_number: int
    page_size: int
    total: int
    total_pages: int
    users: List[UserModel]