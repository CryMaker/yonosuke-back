"""
摘录相关接口。

列表接口支持多条件可选过滤（featured / authorId / language / tag）和分页，
详情接口按 slug 查找，找不到返回 404。
"""
import logging
from typing import Optional
from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.services import excerpt_service
from app.schemas.excerpt import ExcerptOut, ExcerptBrief
from app.schemas.common import SingleResponse, ListResponse, ResponseMeta

logger = logging.getLogger("yonosuke.excerpts")
router = APIRouter(prefix="/api/v1/excerpts", tags=["Excerpts"])


@router.get("", response_model=ListResponse[ExcerptBrief])
def list_excerpts(
    featured: Optional[bool] = Query(None),
    # 前端传 camelCase（authorId），FastAPI 用 alias 自动映射到 author_id
    author_id: Optional[str] = Query(None, alias="authorId"),
    language: Optional[str] = Query(None),
    tag: Optional[str] = Query(None),
    limit: int = Query(20, ge=1, le=50),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
):
    if any(x is not None for x in (featured, author_id, language, tag)):
        logger.debug("list_excerpts filter: featured=%s author=%s lang=%s tag=%s", featured, author_id, language, tag)
    excerpts, total = excerpt_service.get_excerpts(
        db, featured=featured, author_id=author_id, language=language, tag=tag, limit=limit, offset=offset
    )
    return ListResponse(
        data=[ExcerptBrief.model_validate(e) for e in excerpts],
        meta=ResponseMeta(total=total, limit=limit, offset=offset, has_more=(offset + limit) < total),
    )


@router.get("/{slug}", response_model=SingleResponse[ExcerptOut])
def get_excerpt(slug: str, db: Session = Depends(get_db)):
    excerpt = excerpt_service.get_excerpt_by_slug(db, slug)
    if not excerpt:
        logger.warning("excerpt not found: slug=%s", slug)
        raise HTTPException(status_code=404, detail="Not found")
    return SingleResponse(data=ExcerptOut.model_validate(excerpt))
