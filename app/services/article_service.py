"""
文章业务逻辑层。

路由层只管 HTTP 协议（参数解析、状态码），这一层管"怎么查数据库"。
分层的好处：以后换 ORM、加缓存、改查询逻辑，只改这里，路由不动。
"""
from typing import Optional
from sqlalchemy.orm import Session
from app.models.article import Article


def get_articles(
    db: Session,
    featured: Optional[bool] = None,
    tag: Optional[str] = None,
    limit: int = 20,
    offset: int = 0,
) -> tuple[list[Article], int]:
    """查询文章列表，返回 (结果列表, 总条数)，过滤条件可选"""
    query = db.query(Article)

    if featured is not None:
        query = query.filter(Article.featured == featured)
    if tag:
        # JSON 字段的 contains 查询：MySQL 5.7+ 和 SQLite 都原生支持
        query = query.filter(Article.tags.contains(tag))

    total = query.count()
    # 按发布时间倒序，最新的在前面
    articles = query.order_by(Article.published_at.desc()).offset(offset).limit(limit).all()
    return articles, total


def get_article_by_slug(db: Session, slug: str) -> Optional[Article]:
    """按 slug 查单篇文章，slug 上有索引所以很快"""
    return db.query(Article).filter(Article.slug == slug).first()
