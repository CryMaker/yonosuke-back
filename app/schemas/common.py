"""
通用 Pydantic Schema。

定义了：
  - CamelModel：基类，自动把 Python 的 snake_case 字段名转成前端期望的 camelCase
  - ResponseMeta / SingleResponse / ListResponse：统一响应信封
  - ErrorDetail / ErrorResponse：错误响应格式
"""
from typing import TypeVar, Generic
from pydantic import BaseModel


def to_camel(snake: str) -> str:
    """snake_case → camelCase：reading_time_minutes → readingTimeMinutes"""
    parts = snake.split("_")
    return parts[0] + "".join(p.capitalize() for p in parts[1:])


class CamelModel(BaseModel):
    """所有 Schema 的基类。alias_generator 让输出 JSON 自动转 camelCase，
    populate_by_name=True 允许前后端两种命名都能解析。"""
    model_config = {"alias_generator": to_camel, "populate_by_name": True}


T = TypeVar("T")


class ResponseMeta(CamelModel):
    """列表响应的分页元信息"""
    total: int
    limit: int
    offset: int
    has_more: bool


class SingleResponse(CamelModel, Generic[T]):
    """单条响应信封：{ "data": {...} }"""
    data: T


class ListResponse(CamelModel, Generic[T]):
    """列表响应信封：{ "data": [...], "meta": {...} }"""
    data: list[T]
    meta: ResponseMeta


class ErrorDetail(CamelModel):
    """错误详情"""
    code: str
    message: str


class ErrorResponse(CamelModel):
    """错误响应信封：{ "error": { "code": "...", "message": "..." } }"""
    error: ErrorDetail
