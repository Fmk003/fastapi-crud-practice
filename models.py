from tortoise.models import Model
from tortoise import fields
class Hero(Model):
    id = fields.IntField(pk=True)  # 主键字段，自动递增
    name = fields.CharField(max_length=50, unique=True)# 唯一用户名
    email = fields.CharField(max_length=100)  # 邮箱
    class Meta:
        table = "auth_users"  # 自定义表名
        ordering = ['-id']