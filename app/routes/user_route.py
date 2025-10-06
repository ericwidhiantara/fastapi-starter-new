from fastapi import APIRouter, Depends, Query

from app.controller.user_controller import UserController
from app.dependencies import get_user_controller
from app.handler.http_handler import CustomHttpException
from app.models.roles_model import RoleEnum
from app.models.schemas import BaseResp, Meta, UserSummaryModel
from app.models.users_model import (
    FormEditUserModel,
    FormUserModel,
    SystemUser,
    UserModel,
    UserPaginationModel,
)
from app.utils.deps import get_current_user

router = APIRouter()


@router.get('/user/profile', summary='Get details of currently logged-in user', tags=["User"], response_model=BaseResp[SystemUser])
async def get_me(user: SystemUser = Depends(get_current_user)):
    return BaseResp[SystemUser](meta=Meta(message="User login data retrieved successfully."), data=user)


@router.get("/users", summary="Get all users", response_model=BaseResp[UserPaginationModel],
dependencies=[Depends(get_current_user)]
            )
async def get_users(page: int = Query(1, gt=0), limit: int = Query(10, gt=0), search: str = Query(None), role: RoleEnum = Query(None), is_active: bool = Query(None),
                  user_controller: UserController = Depends(get_user_controller)):

    result = await user_controller.get_users_pagination(page, limit, search, role, is_active)

    if result["users"] is None:
        raise CustomHttpException(
            status_code=404,
            message="No users found"
        )
    return BaseResp[UserPaginationModel](meta=Meta(message="All users retrieved successfully."), data=dict(result))


@router.post("/users", summary="Create a new user", response_model=BaseResp,
dependencies=[Depends(get_current_user)]
            )
async def create_user(data: FormUserModel = Depends(), user_controller: UserController = Depends(get_user_controller)):
    res = await user_controller.create_user(data)
    return BaseResp[UserModel](meta=Meta(message="User created successfully."), data=res)


@router.patch("/users/{user_id}", summary="Update a user", response_model=BaseResp,
dependencies=[Depends(get_current_user)]
            )
async def edit_user(data: FormEditUserModel = Depends(), user_controller: UserController = Depends(get_user_controller)):
    res = await user_controller.edit_user(data)

    return BaseResp[UserModel](meta=Meta(message="User updated successfully."), data=res)


@router.get('/users/detail/{user_id}', summary="Get user details", tags=["User"], response_model=BaseResp, dependencies=[Depends(get_current_user)])
async def get_user_detail(user_id: str, user_controller: UserController = Depends(get_user_controller)):
    res = await user_controller.get_user_by_id(user_id)
    return BaseResp[UserModel](meta=Meta(message="User details retrieved successfully by user ID."), data=res)


@router.delete("/users/{user_id}", summary="Delete a user", response_model=BaseResp,
dependencies=[Depends(get_current_user)]
            )
async def delete_user(user_id: str, user_controller: UserController = Depends(get_user_controller)):
    await user_controller.delete_user(user_id)

    return BaseResp(meta=Meta(message="User deleted successfully."))


@router.get("/users/summary", summary="Get user summary", tags=["User"], response_model=BaseResp[UserSummaryModel],
            dependencies=[Depends(get_current_user)])
async def get_user_summary(user_controller: UserController = Depends(get_user_controller)):
    result = await user_controller.get_user_summary()
    return BaseResp(meta=Meta(message="User summary retrieved successfully."), data=result)
