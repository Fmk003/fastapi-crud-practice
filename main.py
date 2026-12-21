import uvicorn
from fastapi import FastAPI
from tortoise.contrib.fastapi import register_tortoise

from crud.crud import create_hero, delete_hero, update_hero
from fastapi_offline import FastAPIOffline
from crud.settings import TORTOISE_ORM

app = FastAPIOffline()

# 应用启动时按配置连接数据库，并登记给所有模型使用
register_tortoise(
    app,
    config=TORTOISE_ORM,
    generate_schemas=False,  # 表已由 aerich 迁移创建
    add_exception_handlers=True,
)


@app.get('/create')
async def create():
    stu = await create_hero('刘睿', '110')
    return stu


@app.get('/update')
async def update(hero_id: int, name: str = None, email: str = None):
    return await update_hero(hero_id, name, email)


@app.get('/delete')
async def delete(hero_id: int):
    await delete_hero(hero_id)
    return {"message": "删除成功"}


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
