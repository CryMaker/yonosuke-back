"""
作者表 ORM 模型。

字段设计对应前端 types/author.ts 的 Author 接口。
主键用字符串而非自增数字，方便 URL 可读（如 /authors/shakespeare）。
"""
from sqlalchemy import Column, String, Text
from app.database import Base


class Author(Base):
    __tablename__ = "authors"

    # 字符串主键，如 "shakespeare"、"lu-xun"
    id = Column(String(100), primary_key=True)
    name = Column(String(200), nullable=False)
    # 作者母语名字，如 "鲁迅"、"Лев Толстой"
    name_native = Column(String(200), nullable=True)
    nationality = Column(String(100), nullable=False)
    # 时代/流派，如 "19th Century"、"Modern Chinese"
    period = Column(String(200), nullable=False)
    bio = Column(Text, nullable=False)
    avatar_url = Column(String(500), nullable=True)
    wikipedia_url = Column(String(500), nullable=True)
