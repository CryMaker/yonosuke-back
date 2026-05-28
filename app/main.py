"""
FastAPI 应用入口。

启动时做的事：
  1. 初始化日志系统
  2. 自动建表（SQLite 没有数据库也能自己创建，MySQL 需要先手动建库）
  3. 注册 CORS 中间件（允许前端 localhost:5173 跨域访问）
  4. 注册请求日志中间件（每个请求自动记录方法、路径、状态码、耗时）
  5. 挂载路由

扩展方式：新增模块后在下面加一行 app.include_router(xxx.router) 即可。
"""
import time
import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from app.logging_config import setup_logging
from app.database import engine, Base
# 必须显式导入模型，否则 Base.metadata.create_all 不知道有哪些表
from app.models.author import Author
from app.models.article import Article
from app.models.excerpt import LiteraryExcerpt
from app.routers import articles, excerpts, authors

logger = logging.getLogger("yonosuke")


@asynccontextmanager
async def lifespan(app: FastAPI):
    """应用生命周期：启动时初始化、关闭时清理"""
    setup_logging()
    logger.info("Yonosuke API starting...")
    Base.metadata.create_all(bind=engine)
    logger.info("Database tables ensured (SQLite auto-created)")
    yield
    logger.info("Yonosuke API shutting down")


app = FastAPI(title="Yonosuke API", version="1.0.0", lifespan=lifespan)

# CORS：只放行前端的开发端口，生产环境换成实际域名
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.middleware("http")
async def log_requests(request: Request, call_next):
    """记录每个 HTTP 请求的方法、完整路径、响应状态码和耗时"""
    start = time.perf_counter()
    response = await call_next(request)
    elapsed = time.perf_counter() - start
    logger.info(
        "%s %s → %s  %.0fms",
        request.method,
        request.url.path + ("?" + request.url.query if request.url.query else ""),
        response.status_code,
        elapsed * 1000,
    )
    return response


# 注册路由
app.include_router(articles.router)
app.include_router(excerpts.router)
app.include_router(authors.router)


@app.get("/")
def root():
    return {"name": "Yonosuke API", "version": "1.0.0", "docs": "/docs"}
