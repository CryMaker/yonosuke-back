"""
应用配置中心。

所有配置项优先从项目根目录的 .env 文件读取，读取不到则使用下面定义的默认值。
这样做到：开发环境靠默认值即开即用（SQLite），生产环境在 .env 里填 MySQL 连接信息即可切换。
"""
from pydantic_settings import BaseSettings
from pathlib import Path


class Settings(BaseSettings):
    # ===== 数据库 =====
    # 默认走 SQLite，无需安装任何数据库就能跑
    # 切 MySQL：在 .env 里设 USE_MYSQL=true，填好下方四项
    db_host: str = "localhost"
    db_port: int = 3306
    db_user: str = "root"
    db_password: str = ""
    db_name: str = "yonosuke"
    use_mysql: bool = False

    # ===== 应用 =====
    app_host: str = "0.0.0.0"
    app_port: int = 8000
    debug: bool = True

    @property
    def database_url(self) -> str:
        """根据 use_mysql 开关自动拼出正确的数据库连接串"""
        if self.use_mysql:
            return (
                f"mysql+pymysql://{self.db_user}:{self.db_password}"
                f"@{self.db_host}:{self.db_port}/{self.db_name}"
                f"?charset=utf8mb4"
            )
        # SQLite 文件就在项目根目录，不用额外装数据库
        db_path = Path(__file__).resolve().parent.parent / "yonosuke.db"
        return f"sqlite:///{db_path}"

    # 告诉 pydantic-settings 从哪个文件读环境变量
    model_config = {
        "env_file": str(Path(__file__).resolve().parent.parent / ".env"),
        "env_file_encoding": "utf-8",
    }


# 全局单例，其他模块直接 import settings 即可
settings = Settings()
