"""
文章表 ORM 模型。

字段设计对应前端 types/article.ts 的 Article 接口。
数据库列用 snake_case（Python 习惯），API 输出时 Pydantic Schema 自动转 camelCase。
"""
from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, JSON
from sqlalchemy.sql import func
from app.database import Base


class Article(Base):
    __tablename__ = "articles"

    id = Column(Integer, primary_key=True, autoincrement=True)
    # slug 是 URL 里的唯一标识，加索引加速查询
    slug = Column(String(200), unique=True, nullable=False, index=True)
    title = Column(String(500), nullable=False)
    excerpt = Column(Text, nullable=False)
    # 正文可能很长，用 Text 而非 String（String 有长度限制）
    content = Column(Text, nullable=False)
    published_at = Column(DateTime, nullable=False)
    updated_at = Column(DateTime, nullable=True)
    reading_time_minutes = Column(Integer, nullable=False)
    # tags 存成 JSON 数组，MySQL 5.7+ 和 SQLite 都原生支持 JSON 查询
    tags = Column(JSON, nullable=False, default=list)
    cover_image = Column(String(500), nullable=True)
    featured = Column(Boolean, nullable=False, default=False)
    # 数据库自动填当前时间，业务代码不操心
    created_at = Column(DateTime, server_default=func.now())
