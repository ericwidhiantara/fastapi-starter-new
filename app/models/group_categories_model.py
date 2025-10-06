from typing import List

from fastapi import Form
from pydantic import BaseModel


class FormGroupCategoryModel:

    def __init__(
            self,
            name: str = Form(..., description="group category full name"),
            description: str = Form(..., description="group category description"),
    ):
        self.name = name
        self.description = description

class FormEditGroupCategoryModel:

    def __init__(
            self,
            id: str = Form(..., description="group category id"),
            name: str = Form(..., description="group category name"),
            description: str = Form(..., description="group category description"),
    ):
        self.id = id
        self.name = name
        self.description = description


class GroupCategoryModel(BaseModel):
    id: str
    description: str
    name: str
    total_group_count: int
    created_at: int
    updated_at: int

class GroupCategoryPaginationModel(BaseModel):
    page_number: int
    page_size: int
    total: int
    total_pages: int
    data: List[GroupCategoryModel]


