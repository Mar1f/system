from django.views.decorators.csrf import csrf_exempt

from apps.mainApp.models import GmUser
from mainApp.service.MaterialOutService import Service
from utils.importmodules import *
from apps.mainApp.models import GmUser, GmMaterialOut, GmLog, GmMaterial

from utils.upload import upload_file


def index(request):
    return render(request, "materialOut/index.html")


def addPage(request):
    materialList = GmMaterial.objects.all().values()
    return render(request, "materialOut/addPage.html", context={'materialList': materialList})


def editPage(request):
    id = request.GET.get('id')
    materialOut = GmMaterialOut.objects.get(id=id)
    materialList = GmMaterial.objects.all().values()
    return render(request, "MaterialOut/editPage.html", context={'materialOut': materialOut, 'materialList':materialList})


def list(request):
    """获取数据"""
    # 获取分页的page和limit
    page = int(request.GET.get('page'))
    limit = int(request.GET.get('limit'))
    name = request.GET.get('name')
    code = request.GET.get('code')
    user = request.GET.get('user')
    time = request.GET.get('time')
    result = Service.listPage(code, name, user, time, page, limit)
    for item in result['list']:
        item['roleid']=request.session.get('user')['roleid']
    res = {'code': 0, 'count': result['count'], 'data': result['list']}
    return JsonResponse(res)



@csrf_exempt
def add(request):
    # 接收传递的值
    rec = request.POST
    Material = GmMaterial.objects.get(id=rec['itemId'])
    # 添加
    try:
        GmMaterialOut.objects.create(code=generate_order_number(), name=Material.name+'('+Material.code+')',  time=rec['time'], user=rec['user'], content=rec['content'],
                                     state=rec['state'], remark=rec['remark'],
                                       itemId=Material.id)
        GmLog.objects.create(username=request.session.get('user')['username'], operation='新增设备维护记录信息',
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
    obj = GmMaterialOut.objects.get(id=rec['id'])
    Material = GmMaterial.objects.get(id=rec['itemId'])
    # 逐一修改属性
    obj.name = Material.name+'('+Material.code+')'
    obj.time = rec['time']
    obj.user = rec['user']
    obj.content = rec['content']
    obj.state = rec['state']
    obj.remark = rec['remark']
    obj.itemId = Material.id
    # 保存
    obj.save()
    GmLog.objects.create(username=request.session.get('user')['username'], operation='编辑设备维护记录信息',
                         time=datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    return JsonResponse({'status': True, 'msg': '编辑成功'})
    # except Exception as e:
    #     return JsonResponse({'status': False, 'msg': '编辑信息信息提交到数据库出现异常，具体原因：' + str(e)})


@csrf_exempt
def delete(request):
    # 接收传递的值
    id = request.POST.get('id')
    # 修改
    try:
        # 获取当前的对象并删除
        GmMaterialOut.objects.get(id=id).delete()
        GmLog.objects.create(username=request.session.get('user')['username'], operation='删除设备维护记录信息',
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