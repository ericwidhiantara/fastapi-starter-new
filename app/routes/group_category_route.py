from typing import List

from fastapi import APIRouter, Depends, Query

from app.controller.group_category_controller import GroupCategoryController
from app.dependencies import get_group_category_controller
from app.handler.http_handler import CustomHttpException
from app.models.group_categories_model import (
    FormEditGroupCategoryModel,
    FormGroupCategoryModel,
    GroupCategoryModel,
    GroupCategoryPaginationModel,
)
from app.models.schemas import BaseResp, Meta
from app.utils.deps import get_current_user

router = APIRouter()


@router.get("/group-category/all", summary="Get all group categories without pagination", response_model=BaseResp[List[GroupCategoryModel]],
dependencies=[Depends(get_current_user)]
            )
async def get_all_group_categories(group_category_controller: GroupCategoryController = Depends(get_group_category_controller)):
    result = await group_category_controller.get_all_group_categories()
    return BaseResp[List[GroupCategoryModel]](meta=Meta(message="All group categories retrieved successfully."), data=result)


@router.get("/group-category", summary="Get all group categories", response_model=BaseResp[GroupCategoryPaginationModel],
dependencies=[Depends(get_current_user)]
            )
async def get_group_categories(page: int = Query(1, gt=0), limit: int = Query(10, gt=0), search: str = Query(None),
                  group_category_controller: GroupCategoryController = Depends(get_group_category_controller)):
    result = await group_category_controller.get_group_categories_pagination(page, limit, search)

    if result["data"] is None:
        raise CustomHttpException(
            status_code=404,
            message="No group categories found"
        )
    result['data'] = result.pop('data')
    return BaseResp[GroupCategoryPaginationModel](meta=Meta(message="All group categories retrieved successfully."), data=dict(result))


@router.post('/group-category', summary="Create new group category", tags=["Group Category"], response_model=BaseResp[GroupCategoryModel],
           dependencies=[Depends(get_current_user)])
async def create_group_category(data: FormGroupCategoryModel = Depends(), group_category_controller: GroupCategoryController = Depends(get_group_category_controller)):
    res = await group_category_controller.create_group_category(data)
    return BaseResp[GroupCategoryModel](meta=Meta(message="Group category created successfully."), data=res)


@router.patch('/group-category', summary="Update group category", tags=["Group Category"], response_model=BaseResp[GroupCategoryModel],
            dependencies=[Depends(get_current_user)])
async def edit_group_category(data: FormEditGroupCategoryModel = Depends(), group_category_controller: GroupCategoryController = Depends(get_group_category_controller)):
    res = await group_category_controller.edit_group_category(data)

    return BaseResp[GroupCategoryModel](meta=Meta(message="Group category updated successfully."), data=res)


@router.get('/group-category/{group_category_id}', summary="Get group category details", tags=["Group Category"], response_model=BaseResp, dependencies=[Depends(get_current_user)])
async def get_group_category_detail(group_category_id: str, group_category_controller: GroupCategoryController = Depends(get_group_category_controller)):
    res = await group_category_controller.get_group_category_by_id(group_category_id)
    return BaseResp[GroupCategoryModel](meta=Meta(message="Group category details retrieved successfully by ID."), data=res)


@router.delete('/group-category/{group_category_id}', summary="Delete group category",tags=["Group Category"], response_model=BaseResp,
             dependencies=[Depends(get_current_user)])
async def delete_group_category(group_category_id: str, group_category_controller: GroupCategoryController = Depends(get_group_category_controller)):
    await group_category_controller.delete_group_category(group_category_id)

    return BaseResp(meta=Meta(message="Group category deleted successfully."))
