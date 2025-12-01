from django.views.decorators.csrf import csrf_exempt
from mainApp.service.PermissionService import PermissionService
from mainApp.service.LogService import LogService
from mainApp.service.UserService import UserService
from utils.importmodules import *
from apps.mainApp.models import GmUser, GmRole, GmPermission, GmLog
import json


def log(request):
    return render(request, "log/index.html")


def log_list(request):
    """获取数据"""
    # 获取分页的page和limit
    page = int(request.GET.get('page'))
    limit = int(request.GET.get('limit'))
    username = request.GET.get('username')
    time = request.GET.get('time')
    result = LogService.logListPage(username, time, page, limit)
    res = {'code': 0, 'count': result['count'], 'data': result['list']}
    return JsonResponse(res)


@csrf_exempt
def log_del(request):
    # 接收传递的值
    id = request.POST.get('id')
    # 修改
    try:
        ids = id.split(",")
        for item in ids:
            # 获取当前的对象并删除
            GmLog.objects.get(id=item).delete()

        return JsonResponse({'status': True, 'msg': '删除成功'})
    except Exception as e:
        return JsonResponse({'status': False, 'msg': '删除信息提交到数据库出现异常，具体原因：' + str(e)})
