"""CRUD 函数：操作 auth_users 表"""
from tortoise import Tortoise, run_async

from crud.models import Hero
from crud.settings import TORTOISE_ORM


async def create_hero(name: str, email: str) -> Hero:
    """增加一条 Hero 记录 → 翻译成 INSERT INTO auth_users ..."""
    hero = await Hero.create(
        name=name,   # id 是自增的，不用手动传
        email=email,
    )
    return hero


async def update_hero(hero_id: int, name: str = None, email: str = None) -> Hero:
    """更新一条 Hero 记录：传了哪个字段就更新哪个，没传的不动"""
    hero = await Hero.get(id=hero_id)
    # 判断用户传递了哪个数据，如果没有传递，就不更新
    if name:
        hero.name = name
    if email:
        hero.email = email
    # 保存
    await hero.save()
    return hero


async def delete_hero(hero_id: int) -> None:
    """删除一条 Hero 记录"""
    hero = await Hero.get(id=hero_id)
    await hero.delete()


# ---------- 查询 ----------
async def get_hero(hero_id: int) -> Hero:
    """查单个：SELECT * FROM auth_users WHERE id = ?"""
    hero = await Hero.get(id=hero_id)
    return hero


async def get_heros(name: str) -> list[Hero]:
    """多条数据 - 完成匹配：WHERE name = '精确值'"""
    stus = await Hero.filter(name=name)
    return stus


async def get_heros2(name: str) -> list[Hero]:
    """模糊查询：WHERE name LIKE '%值%'"""
    stus = await Hero.filter(name__contains=name)
    return stus


async def get_heros3() -> list[Hero]:
    """查全部：SELECT * FROM auth_users"""
    return await Hero.all()


# ---------- 直接运行：python crud.py ----------
async def main():
    await Tortoise.init(config=TORTOISE_ORM)   # ① 连数据库

    # 增：用随机名字，避免 unique 冲突
    import random
    hero = await create_hero(f"英雄{random.randint(1000, 9999)}", "test@example.com")
    print(f"创建成功：ID={hero.id} Name={hero.name}")

    # 查：全部
    all_heros = await get_heros3()
    print("全部数据：", [(h.id, h.name) for h in all_heros])

    # 查：精确匹配（用刚建的名字）
    matched = await get_heros(hero.name)
    print("精确匹配：", [(h.id, h.name) for h in matched])

    # 查：模糊匹配
    fuzzy = await get_heros2("英雄")
    print("模糊查询：", [(h.id, h.name) for h in fuzzy])

    await Tortoise.close_connections()         # ② 关连接


if __name__ == "__main__":
    run_async(main())
