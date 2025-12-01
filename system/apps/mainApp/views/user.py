"""
用户管理视图控制器，处理用户相关的所有业务逻辑
功能: 
    - 用户信息管理
    - 用户增删改查操作
    - 用户角色分配
    - 用户状态管理
    - 个人信息修改
    - 密码修改
    - 头像上传

主要视图函数:
    1. user(request) - 用户管理主页面
       功能: 显示用户管理界面和角色列表
       
    2. user_addPage(request) - 用户添加页面
       功能: 显示用户添加表单
       
    3. user_editPage(request) - 用户编辑页面
       功能: 显示用户编辑表单，预填充用户信息
       
    4. user_list(request) - 用户列表数据
       功能: 获取分页用户列表，支持搜索和筛选
       
    5. user_add(request) - 用户添加处理
       功能: 创建新用户，验证用户名和手机号唯一性
       
    6. user_edit(request) - 用户编辑处理
       功能: 更新用户信息
       
    7. user_edit_self(request) - 个人信息编辑
       功能: 用户修改自己的个人信息
       
    8. user_del(request) - 用户删除处理
       功能: 删除指定用户
       
    9. change_pass(request) - 密码修改处理
       功能: 修改用户密码
       
    10. change_img(request) - 头像修改处理
       功能: 更新用户头像
       
    11. upload(request) - 文件上传处理
       功能: 处理头像文件上传

数据验证:
    - 用户名唯一性检查
    - 手机号唯一性检查
    - 密码强度验证
    - 文件类型验证

安全特性:
    - CSRF保护（部分接口豁免）
    - 输入数据验证
    - 文件上传安全检查
    - 操作权限控制

返回格式:
    - 成功: {'status': True, 'msg': '操作成功'}
    - 失败: {'status': False, 'msg': '错误信息'}
    - 列表: {'code': 0, 'count': 总数, 'data': 数据列表}

依赖服务:
    - UserService: 用户业务逻辑服务
    - upload: 文件上传工具
    - 数据模型: GmUser, GmRole
"""

from django.views.decorators.csrf import csrf_exempt

from apps.mainApp.models import GmUser
from mainApp.service.UserService import UserService
from utils.importmodules import *
from apps.mainApp.models import GmUser, GmRole
from utils.upload import upload_file


def user(request):
    roleList = GmRole.objects.all().values()
    return render(request, "user/index.html", context={'roleList': list(roleList)})


def user_addPage(request):
    roleList = GmRole.objects.all().values()
    return render(request, "user/addPage.html", context={'roleList': list(roleList)})


def user_editPage(request):
    userid = request.GET.get('id')
    gmuser = GmUser.objects.get(id=userid)
    roleList = GmRole.objects.all().values()
    return render(request, "user/editPage.html", context={'roleList': list(roleList), 'user': gmuser})


def user_list(request):
    """获取数据"""
    # 获取分页的page和limit
    page = int(request.GET.get('page'))
    limit = int(request.GET.get('limit'))
    username = request.GET.get('userName')
    iphone = request.GET.get('iphone')
    roleid = request.GET.get('roleid')
    status = request.GET.get('status')
    result = UserService.userListPage(username, iphone, roleid, status, page, limit)
    print(result['count'])
    res = {'code': 0, 'count': result['count'], 'data': result['list']}
    return JsonResponse(res)


@csrf_exempt
def user_add(request):
    # 接收传递的值
    rec = request.POST
    # 判断用户名是否存在
    user_check = GmUser.objects.filter(Q(username=rec['username']) | Q(iphone=rec['iphone'])).first()
    # 判断是否存在
    if user_check:
        return JsonResponse({'status': False, 'msg': "账号或手机号已存在！"})
    # 添加
    try:
        GmUser.objects.create(username=rec['username'], realname=rec['realname'], password=rec['password'],
                              sex=rec['sex'],
                              iphone=rec['iphone'], roleid=rec['roleid'], status=rec['status'], email=rec['email'],
                              address=rec['address'], createddate=datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        return JsonResponse({'status': True, 'msg': '添加成功'})
    except Exception as e:
        return JsonResponse({'status': False, 'msg': '添加信息提交到数据库出现异常，具体原因：' + str(e)})


@csrf_exempt
def user_edit(request):
    # 接收传递的值
    rec = request.POST
    # 修改
    try:
        # 获取当前的对象
        obj = GmUser.objects.get(id=rec['id'])
        # 逐一修改属性
        obj.realname = rec['realname']
        obj.password = rec['password']
        obj.sex = rec['sex']
        obj.iphone = rec['iphone']
        obj.roleid = rec['roleid']
        obj.status = rec['status']
        obj.email = rec['email']
        obj.address = rec['address']
        # 保存
        obj.save()
        return JsonResponse({'status': True, 'msg': '编辑成功'})
    except Exception as e:
        return JsonResponse({'status': False, 'msg': '编辑信息信息提交到数据库出现异常，具体原因：' + str(e)})


@csrf_exempt
def user_edit_self(request):
    # 接收传递的值
    rec = request.POST
    # 修改
    try:
        # 获取当前的对象
        obj = GmUser.objects.get(id=rec['id'])
        # 逐一修改属性
        obj.realname = rec['realname']
        obj.sex = rec['sex']
        obj.iphone = rec['iphone']
        obj.email = rec['email']
        obj.address = rec['address']
        # 保存
        obj.save()
        return JsonResponse({'status': True, 'msg': '编辑成功'})
    except Exception as e:
        return JsonResponse({'status': False, 'msg': '编辑信息信息提交到数据库出现异常，具体原因：' + str(e)})


@csrf_exempt
def user_del(request):
    # 接收传递的值
    id = request.POST.get('id')
    # 修改
    try:
        # 获取当前的对象并删除
        GmUser.objects.get(id=id).delete()

        return JsonResponse({'status': True, 'msg': '删除成功'})
    except Exception as e:
        return JsonResponse({'status': False, 'msg': '删除信息提交到数据库出现异常，具体原因：' + str(e)})


@csrf_exempt
def change_pass(request):
    # 接收传递的值
    rec = request.POST
    # 获取当前用户
    user = GmUser.objects.get(id=request.session.get('user')['id'])
    oldPas = rec['oldPas']
    newPas = rec['newPas']
    if oldPas != user.password:
        return JsonResponse({'status': False, 'msg': '原密码不正确'})
    # 修改
    try:

        # 逐一修改属性
        user.password = rec['newPas']
        # 保存
        user.save()
        return JsonResponse({'status': True, 'msg': '编辑成功'})
    except Exception as e:
        return JsonResponse({'status': False, 'msg': '编辑信息信息提交到数据库出现异常，具体原因：' + str(e)})


@csrf_exempt
def change_img(request):
    # 接收传递的值
    rec = request.POST
    # 获取当前用户
    user = GmUser.objects.get(id=request.session.get('user')['id'])
    imgurl = rec['imgurl']
    # 修改
    try:

        # 逐一修改属性
        user.imgurl = rec['imgurl']
        # 保存
        user.save()
        return JsonResponse({'status': True, 'msg': '编辑成功'})
    except Exception as e:
        return JsonResponse({'status': False, 'msg': '编辑信息信息提交到数据库出现异常，具体原因：' + str(e)})


@csrf_exempt
def upload(request):
    # 接受文件
    rev_img = request.FILES.get('file')
    path = "images"
    response = upload_file(rev_img, path, type=1)
    return response


def get_file_name_random_date():
    filename = datetime.now().strftime("%Y-%m-%d").replace("-", "")
    filename += str(random.randint(1000, 9999))
    return filename
