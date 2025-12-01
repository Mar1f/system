"""
Django应用配置文件，定义mainApp应用的基本配置

功能: 
    - 定义Django应用配置
    - 设置应用名称和路径
    - 配置数据库字段类型
    - 应用初始化设置

配置说明:
    - default_auto_field: 设置默认主键字段类型为BigAutoField
    - name: 定义应用的完整路径名称
    - 继承自Django的AppConfig类

应用特点:
    - 使用BigAutoField作为主键类型，支持更大的数值范围
    - 应用路径为apps.mainApp，符合项目结构
    - 支持Django的自动发现和注册机制

使用场景:
    - Django应用注册
    - 数据库迁移
    - 应用初始化
    - 信号处理配置

    - 应用名称必须与项目结构一致
    - 主键字段类型影响数据库表结构
    - 配置更改后需要重新迁移数据库
"""

from django.apps import AppConfig


class MainappConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.mainApp'
