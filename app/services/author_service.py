"""
作者业务逻辑层。

路由层只管 HTTP 协议，这一层管"怎么查数据库"。
"""
from typing import Optional
from sqlalchemy.orm import Session
from app.models.author import Author


def get_authors(
    db: Session,
    nationality: Optional[str] = None,
    limit: int = 20,
    offset: int = 0,
) -> tuple[list[Author], int]:
    """查询作者列表，返回 (结果列表, 总条数)，可按国籍过滤"""
    query = db.query(Author)

    if nationality:
        query = query.filter(Author.nationality == nationality)

    total = query.count()
    # 按名字字母序排列
    authors = query.order_by(Author.name).offset(offset).limit(limit).all()
    return authors, total


def get_author_by_id(db: Session, author_id: str) -> Optional[Author]:
    """按 id 查单个作者，id 是字符串（如 "shakespeare"）"""
    return db.query(Author).filter(Author.id == author_id).first()
