"""
Django项目初始化文件，配置MySQL数据库连接

功能: 
    - 配置PyMySQL作为MySQL数据库驱动
    - 确保Django与MySQL数据库的兼容性
    - 初始化项目级别的配置

配置说明:
    - 导入PyMySQL模块
    - 将PyMySQL安装为MySQLdb的替代品
    - 使Django能够使用PyMySQL连接MySQL数据库

技术细节:
    - PyMySQL是一个纯Python实现的MySQL客户端库
    - install_as_MySQLdb()函数将PyMySQL注册为MySQLdb
    - 这样Django就可以使用PyMySQL连接MySQL数据库
"""

import pymysql

pymysql.install_as_MySQLdb()
