"""
文章相关接口。

列表接口支持可选过滤（featured / tag）和分页（limit / offset），
详情接口按 slug 查找，找不到返回 404。
"""
import logging
from typing import Optional
from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.services import article_service
from app.schemas.article import ArticleOut, ArticleBrief
from app.schemas.common import SingleResponse, ListResponse, ResponseMeta

logger = logging.getLogger("yonosuke.articles")
router = APIRouter(prefix="/api/v1/articles", tags=["Articles"])


@router.get("", response_model=ListResponse[ArticleBrief])
def list_articles(
    featured: Optional[bool] = Query(None),
    tag: Optional[str] = Query(None),
    limit: int = Query(20, ge=1, le=50),  # ge/le 保证前端传非法值时 FastAPI 直接返回 422
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
):
    if featured is not None or tag:
        logger.debug("list_articles filter: featured=%s tag=%s", featured, tag)
    articles, total = article_service.get_articles(db, featured=featured, tag=tag, limit=limit, offset=offset)
    return ListResponse(
        data=[ArticleBrief.model_validate(a) for a in articles],
        meta=ResponseMeta(total=total, limit=limit, offset=offset, has_more=(offset + limit) < total),
    )


@router.get("/{slug}", response_model=SingleResponse[ArticleOut])
def get_article(slug: str, db: Session = Depends(get_db)):
    article = article_service.get_article_by_slug(db, slug)
    if not article:
        logger.warning("article not found: slug=%s", slug)
        raise HTTPException(status_code=404, detail=f"Article '{slug}' not found")
    return SingleResponse(data=ArticleOut.model_validate(article))
