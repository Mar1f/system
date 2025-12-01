from django.urls import path

# ====匹配当前app的url
from mainApp.views import index, user, role, log, material, materialOut

urlpatterns = [
    # ===后台===#
    path('', index.index),
    # ===首页===#
    path('main/', index.main),
    path('login/', index.login, name='login'),
    path('login/handel/', index.login_handel),
    path('login/logout/', index.logout),
    path('register/', index.register),
    path('register/handel/', index.register_handel),
    path('forgetPas/', index.forgetPas),
    path('forgetPas/handel/', index.forgetPas_handel),
    path('changeImg/', index.changeImg),
    path('changePwd/', index.changePwd),
    path('userInfo/', index.userInfo),
    path('wbeparameterEdit/', index.wbeparameter_edit),

    # ===用户管理===#
    path('user/index/', user.user),
    path('user/addPage/', user.user_addPage),
    path('user/editPage/', user.user_editPage),
    path('user/list/', user.user_list),
    path('user/add/', user.user_add),
    path('user/edit/', user.user_edit),
    path('user/del/', user.user_del),
    path('user/edit_self/', user.user_edit_self),
    path('user/change_pass/', user.change_pass),
    path('user/change_img/', user.change_img),

    # ===角色===#
    path('role/index/', role.role),
    path('role/addPage/', role.role_addPage),
    path('role/editPage/', role.role_editPage),
    path('role/list/', role.role_list),
    path('role/add/', role.role_add),
    path('role/edit/', role.role_edit),
    path('role/del/', role.role_del),

    # ===日志===#
    path('log/index/', log.log),
    path('log/list/', log.log_list),
    path('log/del/', log.log_del),

    # ====图片上传===
    path('upload/', user.upload),

    # ===设备信息===#
    path('material/index/', material.index),
    path('material/addPage/', material.addPage),
    path('material/editPage/', material.editPage),
    path('material/list/', material.list),
    path('material/add/', material.add),
    path('material/edit/', material.edit),
    path('material/del/', material.delete),

    path('materialOut/index/', materialOut.index),
    path('materialOut/addPage/', materialOut.addPage),
    path('materialOut/editPage/', materialOut.editPage),
    path('materialOut/list/', materialOut.list),
    path('materialOut/add/', materialOut.add),
    path('materialOut/edit/', materialOut.edit),
    path('materialOut/del/', materialOut.delete),
]
