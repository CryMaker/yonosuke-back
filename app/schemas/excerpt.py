"""
摘录 Pydantic Schema。

当前 Brief 和 Out 字段相同（摘录内容本身不长），分开定义是为了将来扩展：
将来可能在列表接口隐藏 notes 或 translator，详情接口完整返回。
"""
from typing import Optional
from app.schemas.common import CamelModel


class ExcerptBrief(CamelModel):
    """摘录摘要（列表用）"""
    slug: str
    title: str
    content: str
    source: str
    source_year: Optional[int] = None
    author_id: str
    language: str
    translator: Optional[str] = None
    notes: Optional[str] = None
    tags: list[str]
    featured: bool

    model_config = {**CamelModel.model_config, "from_attributes": True}


class ExcerptOut(CamelModel):
    """摘录详情"""
    slug: str
    title: str
    content: str
    source: str
    source_year: Optional[int] = None
    author_id: str
    language: str
    translator: Optional[str] = None
    notes: Optional[str] = None
    tags: list[str]
    featured: bool

    model_config = {**CamelModel.model_config, "from_attributes": True}
