"""
Django数据模型定义文件，包含系统中所有数据表的结构定义
功能: 
    - 定义数据库表结构
    - 建立模型之间的关系
    - 提供数据验证规则
    - 支持ORM操作

数据模型说明:
    1. GmUser - 用户表
       功能: 存储用户基本信息、登录凭证、个人资料
       字段: 用户名、密码、手机、邮箱、真实姓名、性别、地址、头像等
       
    2. GmRole - 角色表
       功能: 定义系统中的角色类型
       字段: 角色名称、描述、创建者
       
    3. GmPermission - 权限表
       功能: 定义系统权限和菜单结构
       字段: 权限名称、标记、类型、父级权限、URL、图标等
       
    4. GmRolePermission - 角色权限关联表
       功能: 建立角色与权限的多对多关系
       字段: 角色ID、权限ID
       
    5. GmLog - 操作日志表
       功能: 记录用户操作历史
       字段: 用户名、操作内容、时间
       
    6. GmMaterial - 设备信息表
       功能: 存储设备基本信息
       字段: 设备编码、名称、规格、位置、状态、时间
       
    7. GmMaterialOut - 设备出库表
       功能: 记录设备出库和维护记录
       字段: 设备ID、编码、名称、时间、用户、内容、状态、备注
       
    8. GmWbeparameter - 系统参数表
       功能: 存储系统配置参数
       字段: 参数名称、参数值

数据库配置:
    - 使用MySQL数据库
    - 表名前缀: gm_
    - 字符集: utf8mb4
    - 引擎: InnoDB

    - 所有模型都设置了 managed = False，表示由Django管理表结构
    - 主键使用UUID格式，确保唯一性
    - 时间字段使用DateTimeField类型
"""

# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models
import uuid


class GmLog(models.Model):
    id = models.CharField(primary_key=True, max_length=36, default=uuid.uuid4, editable=False)
    username = models.CharField(db_column='userName', max_length=255, blank=True,
                                null=True)  # Field name made lowercase.
    operation = models.CharField(max_length=255, blank=True, null=True)
    time = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        app_label = 'mainApp'
        db_table = 'gm_log'


class GmPermission(models.Model):
    permissionid = models.CharField(primary_key=True, db_column='permissionId', max_length=36, default=uuid.uuid4,
                                    editable=False)  # Field name made lowercase.
    permissionname = models.CharField(db_column='permissionName', max_length=255)  # Field name made lowercase.
    permissionmark = models.CharField(db_column='permissionMark', max_length=255, blank=True,
                                      null=True)  # Field name made lowercase.
    permissiontype = models.CharField(db_column='permissionType', max_length=255, blank=True,
                                      null=True)  # Field name made lowercase.
    parentid = models.CharField(db_column='parentId', max_length=255, blank=True,
                                null=True)  # Field name made lowercase.
    url = models.CharField(max_length=255, blank=True, null=True)
    priority = models.IntegerField(blank=True, null=True)
    available = models.IntegerField(blank=True, null=True)
    createtime = models.DateTimeField(db_column='createTime', blank=True, null=True)  # Field name made lowercase.
    lasttime = models.DateTimeField(db_column='lastTime', blank=True, null=True)  # Field name made lowercase.
    description = models.CharField(max_length=255, blank=True, null=True)
    icon = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        app_label = 'mainApp'
        db_table = 'gm_permission'


class GmRole(models.Model):
    id = models.CharField(primary_key=True, max_length=36, default=uuid.uuid4, editable=False)
    role = models.CharField(max_length=500, blank=True, null=True)
    description = models.CharField(max_length=500, blank=True, null=True)
    createname = models.CharField(db_column='createName', max_length=255, blank=True,
                                  null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        app_label = 'mainApp'
        db_table = 'gm_role'





class GmRolePermission(models.Model):
    roleid = models.CharField(db_column='roleId', max_length=200, blank=True, null=True,
                              editable=False)  # Field name made lowercase.
    permissionid = models.CharField(db_column='permissionId', max_length=200, blank=True,
                                    null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        app_label = 'mainApp'
        db_table = 'gm_role_permission'


class GmUser(models.Model):
    id = models.CharField(primary_key=True, max_length=36, default=uuid.uuid4, editable=False)
    username = models.CharField(db_column='userName', max_length=500, blank=True,
                                null=True)  # Field name made lowercase.
    password = models.CharField(max_length=500, blank=True, null=True)
    salt = models.CharField(max_length=500, blank=True, null=True)
    iphone = models.CharField(max_length=500, blank=True, null=True)
    email = models.CharField(max_length=500, blank=True, null=True)
    createddate = models.DateTimeField(db_column='createdDate', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='updatedDate', blank=True, null=True)  # Field name made lowercase.
    status = models.IntegerField(blank=True, null=True)
    realname = models.CharField(db_column='realName', max_length=255, blank=True,
                                null=True)  # Field name made lowercase.
    sex = models.CharField(max_length=255, blank=True, null=True)
    address = models.CharField(max_length=255, blank=True, null=True)
    imgurl = models.CharField(db_column='imgUrl', max_length=255, blank=True, null=True)  # Field name made lowercase.
    roleid = models.CharField(db_column='roleId', max_length=36, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        app_label = 'mainApp'
        db_table = 'gm_user'


class GmWbeparameter(models.Model):
    id = models.CharField(primary_key=True, max_length=36, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=255, blank=True, null=True)
    cookie = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        app_label = 'mainApp'
        db_table = 'gm_wbeparameter'


class GmMaterial(models.Model):
    id = models.CharField(primary_key=True, max_length=36, default=uuid.uuid4, editable=False)
    code = models.CharField(max_length=500, blank=True, null=True)
    name = models.CharField(max_length=500, blank=True, null=True)
    specification = models.CharField(max_length=500, blank=True, null=True)
    place = models.CharField(max_length=500, blank=True, null=True)
    state = models.CharField(max_length=500, blank=True, null=True)
    time = models.CharField(max_length=500, blank=True, null=True)

    class Meta:
        managed = False
        app_label = 'mainApp'
        db_table = 'gm_material'


class GmMaterialOut(models.Model):
    id = models.CharField(primary_key=True, max_length=36, default=uuid.uuid4, editable=False)
    itemId = models.CharField(max_length=36, blank=True, null=True)
    code = models.CharField(max_length=500, blank=True, null=True)
    name = models.CharField(max_length=500, blank=True, null=True)
    time = models.CharField(max_length=500, blank=True, null=True)
    user = models.CharField(max_length=500, blank=True, null=True)
    content = models.CharField(max_length=500, blank=True, null=True)
    state = models.CharField(max_length=500, blank=True, null=True)
    remark = models.CharField(max_length=500, blank=True, null=True)

    class Meta:
        managed = False
        app_label = 'mainApp'
        db_table = 'gm_materialOut'