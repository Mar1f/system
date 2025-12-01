"""
首页和认证相关视图控制器，处理用户登录、注册、密码管理等核心功能
    - 用户认证和授权
    - 登录和注销处理
    - 用户注册功能
    - 密码找回功能
    - 个人信息管理
    - 系统参数配置
    - 首页展示

主要视图函数:
    1. index(request) - 系统首页
       功能: 显示用户菜单和系统信息
       
    2. login(request) - 登录页面
       功能: 显示登录界面
       
    3. login_handel(request) - 登录处理
       功能: 验证用户凭据，创建会话
       
    4. logout(request) - 注销处理
       功能: 清除用户会话，重定向到登录页
       
    5. register(request) - 注册页面
       功能: 显示用户注册界面
       
    6. register_handel(request) - 注册处理
       功能: 创建新用户账户
       
    7. forgetPas(request) - 密码找回页面
       功能: 显示密码找回界面
       
    8. forgetPas_handel(request) - 密码找回处理
       功能: 发送密码重置邮件
       
    9. userInfo(request) - 用户信息页面
       功能: 显示和编辑用户个人信息
       
    10. changePwd(request) - 修改密码页面
       功能: 显示密码修改界面
       
    11. changeImg(request) - 头像上传页面
       功能: 处理用户头像上传

安全特性:
    - CSRF保护（部分接口豁免）
    - 会话管理
    - 密码验证
    - 用户状态检查
    - 操作日志记录

依赖模块:
    - Django认证系统
    - 邮件发送功能
    - 文件上传处理
    - 权限服务
    - 数据模型
"""

from itertools import groupby
from pathlib import Path

from django.views.decorators.csrf import csrf_exempt

from apps.mainApp.models import GmWbeparameter, GmUser, GmLog
from utils.importmodules import *
from mainApp.service.PermissionService import PermissionService
from django.core.mail import send_mail
import jieba
import wordcloud
from matplotlib import pyplot as plt


# Create your views here.


def index(request):
    result = PermissionService.getMenuInfoByUserId(request.session.get('user')['id'])
    wbeparameter = GmWbeparameter.objects.get(id='1')
    user = GmUser.objects.get(id=request.session.get('user')['id'])
    return render(request, "mainWeb/index.html",
                  context={'menuInfo': result, 'wbeparameter': wbeparameter, 'user': user})


def main(request):


    return render(request, "mainWeb/main.html")




def login(request):
    wbeparameter = GmWbeparameter.objects.get(id='1')
    return render(request, "mainWeb/login.html", context={'wbeparameter': wbeparameter})


@csrf_exempt
def login_handel(request):
    # 用户登录
    username = request.POST.get("username")
    password = request.POST.get("password")
    try:
        # 根据账号获取用户信息
        log_user = GmUser.objects.filter(username=username).first()
        if not log_user:
            return JsonResponse({'status': False, 'msg': '用户不存在'})
        # 判断用户是否禁用
        if not log_user.status:
            return JsonResponse({'status': False, 'msg': '账号已被禁用,请联系管理员'})
        # 验证密码
        if password != log_user.password:
            return JsonResponse({'status': False, 'msg': '密码错误'})
        # =================登录成功================
        # 登录成功写入当前时间
        log_user.updateddate = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_user.save()
        res_data = {'username': log_user.username, 'id': log_user.id, 'realname': log_user.realname,'roleid':log_user.roleid}
        request.session['user'] = res_data
        GmLog.objects.create(username=username, operation='登录',
                             time=datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        return JsonResponse({'status': True, 'msg': '登录成功'})
    except Exception as e:
        return JsonResponse({'status': False, 'msg': '登录系统失败，具体原因：' + str(e)})


def logout(request):
    # 用户注销
    request.session.flush()
    return redirect(reverse('login'))


def register(request):
    wbeparameter = GmWbeparameter.objects.get(id='1')
    return render(request, "mainWeb/register.html", context={'wbeparameter': wbeparameter})


@csrf_exempt
def register_handel(request):
    # 用户注册
    username = request.POST.get("username")
    password = request.POST.get("plainPassword")
    realname = request.POST.get("realname")
    email = request.POST.get("email")
    status = request.POST.get("status")
    # 判断用户名是否存在
    user_check = GmUser.objects.filter(username=username).first()
    # 判断是否存在
    if user_check:
        return JsonResponse({'status': False, 'msg': "账号已存在！"})
    try:
        GmUser.objects.create(username=username, realname=realname, password=password,
                              sex="男",
                              iphone="-", roleid="035e6cd6738c42e5a4112d34e85e0832", status=status, email=email,
                              address="-", createddate=datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        return JsonResponse({'status': True, 'msg': '添加成功'})
    except Exception as e:
        return JsonResponse({'status': False, 'msg': '注册失败，具体原因：' + str(e)})


def forgetPas(request):
    wbeparameter = GmWbeparameter.objects.get(id='1')
    return render(request, "mainWeb/forgetPas.html", context={'wbeparameter': wbeparameter})


@csrf_exempt
def forgetPas_handel(request):
    # 用户注册
    username = request.POST.get("username")
    toEmail = request.POST.get("toEmail")
    # 判断用户名是否存在
    user_check = GmUser.objects.filter(username=username).first()
    # 判断是否存在
    if not user_check:
        return JsonResponse({'status': False, 'msg': "用户名不存在！"})
    if user_check.email != toEmail:
        return JsonResponse({'status': False, 'msg': "用户名和邮箱不符！"})
    try:
        res = send_mail("密码找回", "您的密码为:" + user_check.password, "1156326165@qq.com", [user_check.email])
        if res == 1:
            return JsonResponse({'status': True, 'msg': '发送成功,请前往邮箱查收'})
        else:
            return JsonResponse({'status': True, 'msg': '发送失败,原因:' + str(res)})
    except Exception as e:
        return JsonResponse({'status': False, 'msg': '发送失败，具体原因：' + str(e)})


@csrf_exempt
def wbeparameter_edit(request):
    # 接收传递的值
    rec = request.POST
    # 修改
    try:
        # 获取当前的对象
        obj = GmWbeparameter.objects.get(id=rec['id'])
        # 逐一修改属性
        obj.cookie = rec['cookie']
        obj.save()
        return JsonResponse({'status': True, 'msg': '编辑成功'})
    except Exception as e:
        return JsonResponse({'status': False, 'msg': '编辑信息信息提交到数据库出现异常，具体原因：' + str(e)})


def changePwd(request):
    return render(request, "mainWeb/changePwd.html")


def userInfo(request):
    user = GmUser.objects.get(id=request.session.get('user')['id'])
    return render(request, "mainWeb/userInfo.html", context={'user': user})


def changeImg(request):
    user = GmUser.objects.get(id=request.session.get('user')['id'])
    return render(request, "mainWeb/changeImg.html", context={'user': user})
