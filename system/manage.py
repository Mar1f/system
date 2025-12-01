#!/usr/bin/env python
"""
Django项目的管理脚本，用于执行各种Django管理命令
功能: 
    - 提供Django命令行工具接口
    - 支持数据库迁移、创建超级用户等管理操作
    - 启动开发服务器
    - 运行测试等

使用方法:
    python manage.py runserver     # 启动开发服务器
    python manage.py migrate       # 执行数据库迁移
    python manage.py createsuperuser  # 创建超级用户
    python manage.py collectstatic  # 收集静态文件
"""

"""Django's command-line utility for administrative tasks."""
import os
import sys


def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'pyAdmin1.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
