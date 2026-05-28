"""
文章 Pydantic Schema。

ArticleBrief 用于列表接口（去掉正文减少传输量），ArticleOut 用于详情接口。
from_attributes=True 让 Pydantic 能从 SQLAlchemy ORM 对象直接构建。
"""
from typing import Optional
from datetime import datetime
from app.schemas.common import CamelModel


class ArticleBrief(CamelModel):
    """文章摘要（列表用，不含正文）"""
    slug: str
    title: str
    excerpt: str
    published_at: datetime
    reading_time_minutes: int
    tags: list[str]
    featured: bool

    model_config = {**CamelModel.model_config, "from_attributes": True}


class ArticleOut(CamelModel):
    """文章详情（含完整正文）"""
    slug: str
    title: str
    excerpt: str
    content: str
    published_at: datetime
    updated_at: Optional[datetime] = None
    reading_time_minutes: int
    tags: list[str]
    cover_image: Optional[str] = None
    featured: bool

    model_config = {**CamelModel.model_config, "from_attributes": True}
