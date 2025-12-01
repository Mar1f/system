from django.views.decorators.csrf import csrf_exempt

from apps.mainApp.models import GmUser
from mainApp.service.PermissionService import PermissionService
from mainApp.service.RoleService import RoleService
from mainApp.service.UserService import UserService
from utils.importmodules import *
from apps.mainApp.models import GmUser, GmRole, GmPermission, GmRolePermission
import json


def role(request):
    return render(request, "role/index.html")


def role_addPage(request):
    result = PermissionService.getSubSystemInfo()
    resultList = []
    for item in result:
        lists = GmPermission.objects.filter(parentid=item['subSystemId']).values()
        sonList = []
        for lst in list(lists):
            maps1 = {'name': lst['permissionname'], 'value': lst['permissionid']}
            sonList.append(maps1)
        maps = {'name': item['subSystemName'], 'value': item['subSystemId'], 'list': sonList}
        resultList.append(maps)
    return render(request, "role/addPage.html", context={'sysList': resultList})


def role_editPage(request):
    roleid = request.GET.get('id')
    role = GmRole.objects.get(id=roleid)
    result = PermissionService.getSubSystemInfo()
    resultList = []
    for item in result:
        lists = GmPermission.objects.filter(parentid=item['subSystemId']).values()
        sonList = []
        for lst in list(lists):
            maps1 = {'name': lst['permissionname'], 'value': lst['permissionid'],
                     'checked': PermissionService.thisRoleHavePer(roleid, lst['permissionid'])}
            sonList.append(maps1)
        maps = {'name': item['subSystemName'], 'value': item['subSystemId'], 'list': sonList,
                'checked': PermissionService.thisRoleHavePer(roleid, item['subSystemId'])}
        resultList.append(maps)
    return render(request, "role/editPage.html", context={'sysList': json.dumps(resultList), 'role': role})


def role_list(request):
    """获取数据"""
    # 获取分页的page和limit
    page = int(request.GET.get('page'))
    limit = int(request.GET.get('limit'))
    result = RoleService.roleListPage(page, limit)
    res = {'code': 0, 'count': result['count'], 'data': result['list']}
    return JsonResponse(res)


@csrf_exempt
def role_add(request):
    # 接收传递的值
    rec = request.POST
    try:
        role = GmRole.objects.create(role=rec['role'], description=rec['description'])
        list = rec['permissionsIds'].split(',')
        for item in list:
            PermissionService.allotPermission(role.id, item)
        return JsonResponse({'status': True, 'msg': '添加成功'})
    except Exception as e:
        return JsonResponse({'status': False, 'msg': '添加信息提交到数据库出现异常，具体原因：' + str(e)})


@csrf_exempt
def role_edit(request):
    # 接收传递的值
    rec = request.POST
    # 修改
    try:
        # 获取当前的对象
        obj = GmRole.objects.get(id=rec['id'])
        # 逐一修改属性
        obj.role = rec['role']
        obj.description = rec['description']
        list = rec['permissionsIds'].split(',')
        # 先删除原来的角色权限
        GmRolePermission.objects.filter(roleid=rec['id']).delete()
        for item in list:
            PermissionService.allotPermission(rec['id'], item)
        # 保存
        obj.save()
        return JsonResponse({'status': True, 'msg': '编辑成功'})
    except Exception as e:
        return JsonResponse({'status': False, 'msg': '编辑信息信息提交到数据库出现异常，具体原因：' + str(e)})


@csrf_exempt
def role_del(request):
    # 接收传递的值
    id = request.POST.get('id')
    # 修改
    try:
        # 获取当前的对象并删除
        GmRole.objects.get(id=id).delete()

        return JsonResponse({'status': True, 'msg': '删除成功'})
    except Exception as e:
        return JsonResponse({'status': False, 'msg': '删除信息提交到数据库出现异常，具体原因：' + str(e)})
