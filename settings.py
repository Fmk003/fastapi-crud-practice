import os
from pathlib import Path
from typing import Dict
from dotenv import load_dotenv

load_dotenv(Path(__file__).parent / ".env")

# Tortoise-ORM 配置（纯配置文件，不写任何 Web 服务代码）
TORTOISE_ORM: Dict = {
    "connections": {
        # MySQL 开发环境，从 .env 读取
        "default": os.getenv("DATABASE_URL"),
    },
    "apps": {
        "models": {
            "models": ["crud.models", "aerich.models"],  # 模型模块 + Aerich 迁移模型
            "default_connection": "default",
        }
    },
    "use_tz": False,   # 是否使用时区
    "timezone": "UTC", # 默认时区
    "db_pool": {
        "max_size": 10,      # 最大连接数
        "min_size": 1,       # 最小连接数
        "idle_timeout": 30   # 空闲连接超时（秒）
    }
}
