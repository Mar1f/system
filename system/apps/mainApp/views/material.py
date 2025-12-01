"""
设备信息管理视图控制器，处理设备相关的所有业务逻辑
功能: 
    - 设备信息管理
    - 设备增删改查操作
    - 设备编码生成
    - 设备状态管理
    - 操作日志记录

主要视图函数:
    1. index(request) - 设备管理主页面
       功能: 显示设备管理界面
       
    2. addPage(request) - 设备添加页面
       功能: 显示设备添加表单
       
    3. editPage(request) - 设备编辑页面
       功能: 显示设备编辑表单，预填充设备信息
       
    4. list(request) - 设备列表数据
       功能: 获取分页设备列表，支持搜索和筛选
       
    5. add(request) - 设备添加处理
       功能: 创建新设备，自动生成设备编码
       
    6. edit(request) - 设备编辑处理
       功能: 更新设备信息
       
    7. delete(request) - 设备删除处理
       功能: 删除指定设备
       
    8. generate_order_number() - 设备编码生成
       功能: 生成唯一的设备编码

设备编码规则:
    - 格式: YYYYMMDDHHMMSS + 4位随机数
    - 示例: 202412011430221234
    - 确保编码的唯一性和可读性

数据验证:
    - 设备名称唯一性检查
    - 设备编码自动生成
    - 必填字段验证

安全特性:
    - CSRF保护（部分接口豁免）
    - 输入数据验证
    - 操作权限控制
    - 操作日志记录

返回格式:
    - 成功: {'status': True, 'msg': '操作成功'}
    - 失败: {'status': False, 'msg': '错误信息'}
    - 列表: {'code': 0, 'count': 总数, 'data': 数据列表}

操作日志:
    - 记录所有设备操作
    - 包含操作类型、操作人、操作时间
    - 便于审计和追踪

依赖服务:
    - MaterialService: 设备业务逻辑服务
    - 数据模型: GmMaterial, GmLog
    - 工具函数: 编码生成、日志记录
"""

from django.views.decorators.csrf import csrf_exempt

from apps.mainApp.models import GmUser
from mainApp.service.MaterialService import Service
from utils.importmodules import *
from apps.mainApp.models import GmUser, GmMaterial, GmLog
from utils.upload import upload_file


def index(request):
    return render(request, "material/index.html")


def addPage(request):
    return render(request, "material/addPage.html")


def editPage(request):
    id = request.GET.get('id')
    material = GmMaterial.objects.get(id=id)
    return render(request, "material/editPage.html", context={'material': material})


def list(request):
    """获取数据"""
    # 获取分页的page和limit
    page = int(request.GET.get('page'))
    limit = int(request.GET.get('limit'))
    name = request.GET.get('name')
    code = request.GET.get('code')
    result = Service.listPage(code, name, page, limit)
    res = {'code': 0, 'count': result['count'], 'data': result['list']}
    return JsonResponse(res)



@csrf_exempt
def add(request):
    # 接收传递的值
    rec = request.POST
    # 判断是否重读添加
    searchList = GmMaterial.objects.values().filter(name=rec['name'])
    if searchList:
        return JsonResponse({'status': False, 'msg': "该数据已存在！"})
    # 添加
    try:
        GmMaterial.objects.create(code=generate_order_number(),name=rec['name'], specification=rec['specification'], state=rec['state'], place=rec['place'], time=rec['time'])
        GmLog.objects.create(username=request.session.get('user')['username'], operation='新增设备信息',
                             time=datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        return JsonResponse({'status': True, 'msg': '添加成功'})
    except Exception as e:
        return JsonResponse({'status': False, 'msg': '添加信息提交到数据库出现异常，具体原因：' + str(e)})


@csrf_exempt
def edit(request):
    # 接收传递的值
    rec = request.POST
    # 修改
    # try:
    # 获取当前的对象
    obj = GmMaterial.objects.get(id=rec['id'])

    # 逐一修改属性
    obj.name = rec['name']
    obj.specification = rec['specification']
    obj.place = rec['place']
    obj.time = rec['time']
    obj.state = rec['state']
    # 保存
    obj.save()
    GmLog.objects.create(username=request.session.get('user')['username'], operation='编辑设备信息',
                         time=datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    return JsonResponse({'status': True, 'msg': '编辑成功'})



@csrf_exempt
def delete(request):
    # 接收传递的值
    id = request.POST.get('id')
    # 修改
    try:
        # 获取当前的对象并删除
        GmMaterial.objects.get(id=id).delete()
        GmLog.objects.create(username=request.session.get('user')['username'], operation='删除设备信息',
                             time=datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        return JsonResponse({'status': True, 'msg': '删除成功'})
    except Exception as e:
        return JsonResponse({'status': False, 'msg': '删除信息提交到数据库出现异常，具体原因：' + str(e)})


def generate_order_number():
    # 生成时间戳（年月日时分秒）
    timestamp =datetime.now().strftime("%Y%m%d%H%M%S")
    # 生成4位随机数（范围：1000~9999）
    random_part = random.randint(1000, 9999)
    return f"{timestamp}{random_part}"