"""
日志配置中心。

两条输出通道：
  1. 控制台（INFO 级别）—— 开发时实时看
  2. 文件（DEBUG 级别）—— 排查问题时翻历史

日志文件每天午夜自动轮转：
  yonosuke.log           ← 今天
  yonosuke.log.2026-05-27 ← 昨天
  yonosuke.log.2026-05-26 ← 前天（最多保留 30 天，超了自动删）
"""
import logging
import logging.handlers
from pathlib import Path
import sys

if sys.platform == "win32":
    LOG_DIR = Path(__file__).resolve().parent.parent / "yonosuke_logs"
else:
    LOG_DIR = Path(__file__).resolve().parent.parent.parent / "yonosuke_logs"

def setup_logging(level: int = logging.DEBUG) -> None:
    LOG_DIR.mkdir(exist_ok=True)

    fmt = logging.Formatter(
        "%(asctime)s | %(levelname)-7s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    # 控制台：只打 INFO 及以上，太细节的 debug 不刷屏
    console = logging.StreamHandler()
    console.setLevel(logging.INFO)
    console.setFormatter(fmt)

    # 文件：DEBUG 全量留存，出问题时用得到
    file_handler = logging.handlers.TimedRotatingFileHandler(
        filename=LOG_DIR / "yonosuke.log",
        when="midnight",      # 每天午夜切文件
        interval=1,           # 间隔 1 天
        backupCount=30,        # 保留 30 天
        encoding="utf-8",
    )
    file_handler.suffix = "%Y-%m-%d"   # 旧文件加日期后缀
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(fmt)

    # 根 logger：清掉默认 handler，换上我们自己的
    root = logging.getLogger()
    root.setLevel(level)
    root.handlers.clear()
    root.addHandler(console)
    root.addHandler(file_handler)

    # 三方库太吵，降到 WARNING
    logging.getLogger("sqlalchemy.engine").setLevel(logging.WARNING)
    logging.getLogger("uvicorn.access").setLevel(logging.WARNING)
