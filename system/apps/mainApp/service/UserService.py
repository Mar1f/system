from apps.mainApp.models import GmUser
from utils.importmodules import *
from django.core.paginator import Paginator, Page


class UserService:
    @classmethod
    def userListPage(cls, username, iphone, roleid, status, page, limit):
        userList = GmUser.objects.all().values()
        if username is not None and username != "":
            userList = userList.filter(username__icontains=username)
        if iphone is not None and iphone != "":
            userList = userList.filter(iphone__icontains=iphone)
        if roleid is not None and roleid != "":
            userList = userList.filter(roleid=roleid)
        if status is not None and status != "":
            userList = userList.filter(status=status)
        count = len(userList);
        paginator = Paginator(userList, limit)
        userList = paginator.page(number=page)

        result = {'count': count, 'list': list(userList)}
        return result
