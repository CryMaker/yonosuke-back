"""
文学摘录表 ORM 模型。

字段设计对应前端 types/excerpt.ts 的 Excerpt 接口。
author_id 是字符串外键，指向 authors 表的 id 字段。
"""
from sqlalchemy import Column, Integer, String, Text, Boolean, JSON, ForeignKey
from app.database import Base


class LiteraryExcerpt(Base):
    __tablename__ = "excerpts"

    id = Column(Integer, primary_key=True, autoincrement=True)
    # slug 是 URL 里的唯一标识
    slug = Column(String(200), unique=True, nullable=False, index=True)
    title = Column(String(500), nullable=False)
    content = Column(Text, nullable=False)
    # 出处信息（书名、章节等）
    source = Column(String(500), nullable=False)
    source_year = Column(Integer, nullable=True)
    # 字符串外键，指向 authors 表，方便直接用有意义的 id
    author_id = Column(String(100), ForeignKey("authors.id"), nullable=False)
    # 语言代码：zh / en / ru 等
    language = Column(String(10), nullable=False)
    translator = Column(String(200), nullable=True)
    # 备注：个人阅读笔记、背景信息等
    notes = Column(Text, nullable=True)
    tags = Column(JSON, nullable=False, default=list)
    featured = Column(Boolean, nullable=False, default=False)
