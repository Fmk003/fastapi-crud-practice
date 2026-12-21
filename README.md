# FastAPI CRUD 与数据库迁移实践

基于黑马 FastAPI 课程，完成从内存字典存储迁移到 MySQL 数据库的 CRUD 实践，练习 Tortoise ORM 模型定义、Aerich 迁移与依赖注入。

## 技术栈

- FastAPI：Web 框架与路由
- Tortoise ORM：异步 ORM，操作 MySQL
- Aerich：数据库迁移（替代 create_all，支持表结构变更）
- FastAPIOffline：离线接口文档

## 项目结构

```
crud/
├── crud.py        # 数据操作层：增删改查 + 条件筛选 + 模糊查询
├── main.py        # 路由层：create/update/delete 接口
├── models.py      # Hero 表模型
├── settings.py    # 数据库配置（从 .env 读取）
└── pyproject.toml # Aerich 迁移配置
```

## 本地运行

```bash
pip install -r requirements.txt
cp .env.example .env    # 按你的数据库修改
```

在上级目录启动：

```bash
cd ..
uvicorn crud.main:app --reload
```

打开 http://127.0.0.1:8000/docs 查看接口。

## 实现要点

- Hero 模型映射 `auth_users` 表，字段含 id（自增主键）、name（唯一）、email
- CRUD 函数：`create_hero` / `update_hero` / `delete_hero` / `get_hero` / `get_heros` / `get_heros2` / `get_heros3`
- 精确匹配用 `filter(name=...)`，模糊查询用 `filter(name__contains=...)`（对应 SQL LIKE）
- Aerich 迁移：`aerich init -t settings.TORTOISE_ORM` → `aerich init-db` → 改模型后 `aerich migrate -m "说明"` → `aerich upgrade`
