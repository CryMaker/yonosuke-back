"""
数据库连接层。

engine 是整个应用共享的数据库引擎（全局唯一）。
SessionLocal 是会话工厂，每次请求来的时候现场创建一个新会话，用完即关。
Base 是所有 ORM 模型的父类，models/ 下的表模型都继承它。
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.config import settings

# pool_pre_ping：每次从连接池取出连接时先 ping 一下，确保没断开（MySQL 默认 8 小时断连）
# pool_recycle：连接超过 1 小时自动回收，避免 MySQL 端已关闭但池子里还保留的僵死连接
engine = create_engine(settings.database_url, pool_pre_ping=True, pool_recycle=3600)

# autocommit=False：手动控制事务提交，避免自动提交导致数据不一致
# autoflush=False：手动控制 flush 时机，查询和写入分离
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    """FastAPI 依赖注入用的数据库会话生成器。

    每个 HTTP 请求进来时创建一个新会话，请求结束时自动关闭，
    无论中间是否抛异常（finally 保证关闭）。
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
