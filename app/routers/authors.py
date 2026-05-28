"""
作者相关接口。

列表接口支持国籍过滤和分页，详情接口按 id 查找。
作者 id 使用字符串（如 "shakespeare"），比数字 ID 更具可读性。
"""
import logging
from typing import Optional
from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.services import author_service
from app.schemas.author import AuthorOut, AuthorBrief
from app.schemas.common import SingleResponse, ListResponse, ResponseMeta

logger = logging.getLogger("yonosuke.authors")
router = APIRouter(prefix="/api/v1/authors", tags=["Authors"])


@router.get("", response_model=ListResponse[AuthorBrief])
def list_authors(
    nationality: Optional[str] = Query(None),
    limit: int = Query(20, ge=1, le=50),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
):
    authors, total = author_service.get_authors(db, nationality=nationality, limit=limit, offset=offset)
    return ListResponse(
        data=[AuthorBrief.model_validate(a) for a in authors],
        meta=ResponseMeta(total=total, limit=limit, offset=offset, has_more=(offset + limit) < total),
    )


@router.get("/{author_id}", response_model=SingleResponse[AuthorOut])
def get_author(author_id: str, db: Session = Depends(get_db)):
    author = author_service.get_author_by_id(db, author_id)
    if not author:
        logger.warning("author not found: id=%s", author_id)
        raise HTTPException(status_code=404, detail="Not found")
    return SingleResponse(data=AuthorOut.model_validate(author))
