from pydantic import BaseModel
from typing import Optional, Any, Generic, TypeVar

T = TypeVar('T')

class Meta(BaseModel):
    code: int = 200
    message: str = "success"
    error: bool = False


class BaseResp(BaseModel, Generic[T]):
    meta: Meta = Meta()
    data: Optional[T] = None
