from apps.mainApp.models import GmMaterialOut
from utils.importmodules import *
from django.core.paginator import Paginator, Page


class Service:
    @classmethod
    def listPage(cls, code, name, user, time, page, limit):
        resultList = GmMaterialOut.objects.all().values().order_by('time')
        if code is not None and code != "":
            resultList = resultList.filter(code__icontains=code)
        if name is not None and name != "":
            resultList = resultList.filter(name__icontains=name)
        if user is not None and user != "":
            resultList = resultList.filter(user__icontains=user)
        if time is not None and time != "":
            resultList = resultList.filter(time__icontains=time)
        count = len(resultList);
        paginator = Paginator(resultList, limit)
        resultList = paginator.page(number=page)
        result = {'count': count, 'list': list(resultList)}
        return result
