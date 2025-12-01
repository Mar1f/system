"""
Django项目主URL配置文件，定义项目的URL路由规则
功能: 
    - 定义项目级别的URL路由
    - 配置静态文件和媒体文件服务
    - 集成子应用的URL配置
    - 提供Django管理后台访问

URL路由说明:
    1. / - 根路径重定向
       功能: 自动重定向到主应用
       访问: http://localhost:8000/ -> http://localhost:8000/main/
       
    2. admin/ - Django管理后台
       功能: 提供Django内置的管理界面
       访问: http://localhost:8000/admin/
       
    3. main/ - 主应用路由
       功能: 包含系统所有业务功能的URL
       包含: 用户管理、设备管理、权限管理等
       访问: http://localhost:8000/main/
       
    4. 静态文件服务
       功能: 提供CSS、JS、图片等静态资源访问
       配置: 自动映射STATIC_URL到STATICFILES_DIRS
       
    5. 媒体文件服务
       功能: 提供用户上传文件的访问
       配置: 自动映射MEDIA_URL到MEDIA_ROOT

URL配置特点:
    - 模块化设计，主应用URL独立配置
    - 支持静态文件和媒体文件服务
    - 包含Django管理后台
    - 使用include()函数集成子应用
    - 根路径自动重定向

注意事项:
    - 开发环境自动提供静态文件服务
    - 生产环境需要配置Web服务器处理静态文件
    - 媒体文件路径需要确保安全性
"""

"""pyAdmin1 URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.shortcuts import redirect
from django.conf import settings
from django.urls import path, include
from django.conf.urls.static import static

def redirect_to_main(request):
    """重定向到主应用"""
    return redirect('/main/')

urlpatterns = [
    # 根路径重定向到主应用
    path('', redirect_to_main, name='root'),
    path('admin/', admin.site.urls),
    # ====系统功能====
    path('main/', include('mainApp.urls')),
]
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
