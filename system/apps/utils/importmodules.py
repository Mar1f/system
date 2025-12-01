"""
文件名: importmodules.py
描述: 常用模块导入文件，集中管理项目中常用的Python模块导入
作者: 系统开发团队
创建时间: 2024年
版本: 1.0
功能: 
    - 集中管理常用模块导入
    - 简化其他文件的导入语句
    - 统一导入规范
    - 减少重复导入代码

包含的模块:
    - Django核心模块（shortcuts, http, db等）
    - 时间处理模块（datetime, date, timedelta）
    - 数据库查询模块（Q, Sum）
    - 系统模块（os, random, uuid）
    - 项目自定义模块（sqlhelper）

使用方式:
    在其他文件中使用: from utils.importmodules import *
    这样可以一次性导入所有常用模块

导入的模块说明:
    - render, HttpResponse, redirect, reverse: Django视图相关
    - JsonResponse, FileResponse: Django响应相关
    - datetime, date, timedelta: 时间处理
    - Q, Sum: Django ORM查询
    - random: 随机数生成
    - settings: Django配置
    - sqlhelper: 数据库操作工具
    - os: 操作系统接口
    - uuid: 唯一标识符生成
"""

# 引入常见的基础模块
from django.shortcuts import render, HttpResponse, redirect, reverse
from django.http import JsonResponse, FileResponse
from datetime import datetime, date, timedelta
from django.db.models import Q, Sum
import random
from django.conf import settings
from utils import sqlhelper
import os
import uuid
