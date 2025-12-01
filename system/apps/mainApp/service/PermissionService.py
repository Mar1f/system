from utils.importmodules import *


class PermissionService:
    @classmethod
    def getMenuInfoByUserId(cls, userId):
        if userId == "" and userId is None:
            return []
        sql = """	select p.PermissionID as menuId,p.PermissionName as menuName,p.URL as menuURL,p.ParentID as perentMenuId,
		p.Available as available,p.Description as menuDesc,p.PermissionMark as menuMark,p.Icon as icon,p.PermissionType,p.Priority,
		p.CreateTime,p.LastTime from gm_role_permission,gm_user,gm_permission p
		LEFT JOIN gm_permission pa on p.parentId = pa.PermissionID
		WHERE
		p.PermissionType='menu' and p.Available=1 
		and gm_role_permission.permissionId=p.permissionId and gm_role_permission.roleId=gm_user.roleId and gm_user.id='%s'
		ORDER BY p.priority""" % (userId)
        response = sqlhelper.get_db_data_dict(sql,
                                              ['F_ModuleId', 'F_FullName', 'F_UrlAddress', 'F_ParentId', 'available',
                                               'menuDesc', 'menuMark', 'F_Icon', 'PermissionType', 'Priority',
                                               'CreateTime', 'LastTime'])
        if response['status']:

            return response['data']
        else:
            return []

    @classmethod
    def getSubSystemInfo(cls):
        sql = """	select permissionId as subSystemId,permissionName as subSystemName,parentId as teamId,url as url,permissionMark as mark
				,permissionType as permissionType ,priority as priority,icon as img,description as description from gm_permission where permissionType = 'menu' and parentId='0'
		order by priority"""
        response = sqlhelper.get_db_data_dict(sql,
                                              ['subSystemId', 'subSystemName', 'teamId', 'mark', 'url',
                                               'permissionType',
                                               'priority', 'img', 'description'])
        if response['status']:

            return response['data']
        else:
            return []

    @classmethod
    def allotPermission(cls, roleid, permissionid):
        sql = "insert into gm_role_permission (roleId,permissionId) values (%s,%s)"
        response = sqlhelper.bluk_insert(sql, [[roleid, permissionid]])
        if response['status']:
            return True
        else:
            return False

    @classmethod
    def thisRoleHavePer(cls, roleid, perId):
        result = False
        sql = """select distinct gm_permission.* from gm_permission,gm_role_permission
			where gm_role_permission.roleId='%s' and gm_role_permission.permissionId=gm_permission.permissionId""" % (
            roleid)
        response = sqlhelper.get_db_data_dict(sql,
                                              ['permissionId', 'permissionName', 'permissionMark', 'permissionType',
                                               'parentId', 'url',
                                               'priority', 'available', 'createTime', 'lastTime', 'description',
                                               'icon'])

        for item in response['data']:
            if item['permissionId'] == perId:
                result = True
                break

        return result
