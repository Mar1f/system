
## 系统概述

这是一个基于 Django 框架开发的企业级管理系统
## 项目结构

```
代码/system/
├── apps/                    # 应用模块目录
│   ├── utils/              # 工具类模块
│   ├── upload/             # 文件上传模块
│   ├── static/             # 静态资源文件
│   └── mainApp/            # 主应用模块
├── pyAdmin1/               # Django项目配置目录
├── templates/              # 模板文件目录
├── db.sqlite3             # SQLite数据库文件
└── manage.py              # Django管理脚本
```

## 详细模块说明

### 1. apps/utils/ - 工具类模块

#### sqlhelper.py (4.9KB, 167行)
**功能**: 数据库操作标准化工具类
- **conn_db()**: 数据库连接函数，返回连接状态和连接对象
- **get_db_data(sql)**: 执行查询SQL，返回查询结果
- **update_db(sql)**: 执行增删改SQL，支持事务回滚
- **bluk_insert(sql, data)**: 批量插入数据
- **get_db_data_dict(sql, keys)**: 返回字典格式的查询结果

**特点**: 
- 统一的异常处理机制
- 支持事务回滚
- 返回标准化的结果格式

#### upload.py (1.4KB, 47行)
**功能**: 文件上传处理模块
- **upload_file(file, path, type)**: 文件上传主函数
  - `file`: 上传的文件对象
  - `path`: 子目录路径
  - `type`: 命名方式（1=日期+随机数，2=UUID）
- **get_file_name_random_date()**: 生成日期+随机数的文件名

**特点**:
- 支持多种文件命名方式
- 自动创建目录结构
- 统一的错误处理

#### importmodules.py (340B, 11行)
**功能**: 常用模块导入文件
- 集中管理所有常用模块的导入
- 包含Django核心模块、数据库操作、时间处理等
- 简化其他文件的导入语句

### 2. apps/upload/ - 文件上传模块

#### images/ 目录
- 存储上传的图片文件
- 按日期或UUID命名规则组织文件

### 3. apps/static/ - 静态资源模块

#### css/ 目录
- **bootstrap.min.css**: Bootstrap框架样式
- **style.css**: 自定义主样式文件
- **dataTables.bootstrap5.min.css**: 数据表格样式
- **bootstrap-icons.css**: Bootstrap图标库
- **dark-theme.css/light-theme.css**: 深色/浅色主题
- **其他**: 各种UI组件样式文件

#### js/ 目录
- **jquery.min.js**: jQuery核心库
- **bootstrap.bundle.min.js**: Bootstrap JavaScript
- **index.js**: 主页面JavaScript逻辑
- **app.js**: 应用核心JavaScript
- **dataTables相关**: 数据表格功能
- **其他**: 各种UI交互组件

#### 其他静态资源
- **img/**: 图片资源
- **Fonts/font/**: 字体文件
- **common/**: 公共资源

### 4. apps/mainApp/ - 主应用模块

#### models.py (6.8KB, 138行)
**数据模型定义**:

1. **GmUser** - 用户表
   - 用户基本信息：用户名、密码、手机、邮箱
   - 个人资料：真实姓名、性别、地址、头像
   - 状态管理：创建时间、更新时间、状态

2. **GmRole** - 角色表
   - 角色名称和描述
   - 创建者信息

3. **GmPermission** - 权限表
   - 权限名称、标记、类型
   - 层级结构：父级权限ID
   - 界面相关：URL、图标、优先级

4. **GmRolePermission** - 角色权限关联表
   - 角色与权限的多对多关系

5. **GmLog** - 操作日志表
   - 记录用户操作历史
   - 包含用户名、操作内容、时间

6. **GmMaterial** - 设备信息表
   - 设备编码、名称、规格
   - 位置、状态、时间信息

7. **GmMaterialOut** - 设备出库表
   - 设备出库记录
   - 包含用户、内容、状态、备注

8. **GmWbeparameter** - 系统参数表
   - 存储系统配置参数

#### urls.py (2.4KB, 69行)
**URL路由配置**:

1. **后台管理路由**
   - 首页、登录、注册、密码管理
   - 用户信息修改、头像上传

2. **用户管理路由**
   - 用户列表、添加、编辑、删除
   - 个人信息修改、密码修改

3. **角色管理路由**
   - 角色列表、添加、编辑、删除

4. **日志管理路由**
   - 日志查看、删除

5. **设备管理路由**
   - 设备信息管理：增删改查
   - 设备出库管理：增删改查

#### views/ 目录 - 视图控制器

1. **index.py** - 首页和认证相关视图
   - 登录、注册、密码找回
   - 用户信息管理

2. **user.py** - 用户管理视图
   - 用户CRUD操作
   - 个人信息管理

3. **role.py** - 角色管理视图
   - 角色CRUD操作

4. **log.py** - 日志管理视图
   - 日志查看和删除

5. **material.py** - 设备信息管理视图
   - 设备信息CRUD操作

6. **materialOut.py** - 设备出库管理视图
   - 设备出库记录管理

#### 其他文件
- **apps.py**: Django应用配置
- **admin.py**: Django管理后台配置
- **tests.py**: 单元测试文件
- **middleware/**: 中间件目录
- **service/**: 业务逻辑服务层
- **templates/**: 模板文件目录
- **migrations/**: 数据库迁移文件

## 系统特点

### 1. 模块化设计
- 清晰的目录结构，便于维护和扩展
- 工具类模块化，提高代码复用性

### 2. 权限管理
- 基于角色的权限控制(RBAC)
- 支持权限层级结构
- 完整的操作日志记录

### 3. 文件管理
- 统一的文件上传处理
- 支持多种文件命名方式
- 安全的文件存储机制

### 4. 数据库操作
- 标准化的数据库操作接口
- 完善的异常处理和事务管理
- 支持批量操作

### 5. 前端界面
- 基于Bootstrap的现代化UI
- 响应式设计，支持多设备访问
- 丰富的交互组件

## 技术栈

- **后端**: Django 3.x/4.x
- **数据库**: SQLite (开发) / MySQL (生产)
- **前端**: Bootstrap 5, jQuery, DataTables
- **文件处理**: Python标准库
- **权限管理**: 自定义RBAC实现

## 部署说明

1. **环境要求**
   - Python 3.7+
   - Django 3.x/4.x
   - 数据库支持
# 1. 创建新的conda环境（建议使用Python 3.8或3.9，与Django 3.2.23兼容）
conda create -n tieluxinghao python=3.9

# 2. 激活新创建的环境
conda activate tieluxinghao

# 3. 进入项目目录
cd 代码/system

# 4. 使用pip安装requirements.txt中的依赖
pip install -r requirements.txt
2. **安装步骤**
   ```bash
   pip install -r requirements.txt
   ## 数据库导入
   python manage.py migrate     
   python manage.py runserver
   ```

3. **配置说明**
   - 数据库配置在 `pyAdmin1/settings.py`
   - 静态文件配置在 `settings.py`
   - 上传文件路径配置在 `settings.py`

## 开发指南

### 添加新功能
1. 在 `mainApp/models.py` 中定义数据模型
2. 在 `mainApp/views/` 中创建视图函数
3. 在 `mainApp/urls.py` 中添加URL路由
4. 在 `templates/` 中创建模板文件

### 工具类使用
- 数据库操作使用 `utils.sqlhelper` 模块
- 文件上传使用 `utils.upload` 模块
- 常用导入使用 `utils.importmodules`

## 维护说明

- 定期备份数据库文件
- 监控日志文件大小
- 定期清理上传文件
- 及时更新依赖包版本

---

*本系统采用模块化设计，具有良好的可扩展性和维护性，适合中小型企业的设备管理系统需求。* 