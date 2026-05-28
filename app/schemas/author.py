"""
作者 Pydantic Schema。

AuthorBrief 用于列表接口（去掉 bio 等大文本字段），AuthorOut 用于详情接口。
"""
from typing import Optional
from app.schemas.common import CamelModel


class AuthorOut(CamelModel):
    """作者详情（含完整 bio）"""
    id: str
    name: str
    name_native: Optional[str] = None
    nationality: str
    period: str
    bio: str
    avatar_url: Optional[str] = None
    wikipedia_url: Optional[str] = None

    model_config = {**CamelModel.model_config, "from_attributes": True}


class AuthorBrief(CamelModel):
    """作者摘要（列表用，不含 bio）"""
    id: str
    name: str
    name_native: Optional[str] = None
    nationality: str
    period: str

    model_config = {**CamelModel.model_config, "from_attributes": True}
