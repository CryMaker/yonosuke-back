"""
摘录业务逻辑层。

路由层只管 HTTP 协议，这一层管"怎么查数据库"。
"""
from typing import Optional
from sqlalchemy.orm import Session
from app.models.excerpt import LiteraryExcerpt


def get_excerpts(
    db: Session,
    featured: Optional[bool] = None,
    author_id: Optional[str] = None,
    language: Optional[str] = None,
    tag: Optional[str] = None,
    limit: int = 20,
    offset: int = 0,
) -> tuple[list[LiteraryExcerpt], int]:
    """查询摘录列表，返回 (结果列表, 总条数)，支持多条件可选过滤"""
    query = db.query(LiteraryExcerpt)

    if featured is not None:
        query = query.filter(LiteraryExcerpt.featured == featured)
    if author_id:
        query = query.filter(LiteraryExcerpt.author_id == author_id)
    if language:
        query = query.filter(LiteraryExcerpt.language == language)
    if tag:
        # JSON 字段的 contains 查询，MySQL 5.7+ 和 SQLite 都支持
        query = query.filter(LiteraryExcerpt.tags.contains(tag))

    total = query.count()
    # 按 id 倒序，新建的在前面
    excerpts = query.order_by(LiteraryExcerpt.id.desc()).offset(offset).limit(limit).all()
    return excerpts, total


def get_excerpt_by_slug(db: Session, slug: str) -> Optional[LiteraryExcerpt]:
    """按 slug 查单条摘录"""
    return db.query(LiteraryExcerpt).filter(LiteraryExcerpt.slug == slug).first()
