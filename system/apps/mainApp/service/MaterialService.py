from apps.mainApp.models import GmMaterial
from utils.importmodules import *
from django.core.paginator import Paginator, Page


class Service:
    @classmethod
    def listPage(cls, code,name, page, limit):
        resultList = GmMaterial.objects.all().values().order_by('time')
        if code is not None and code != "":
            resultList = resultList.filter(code__icontains=code)
        if name is not None and name != "":
            resultList = resultList.filter(name__icontains=name)
        count = len(resultList);
        paginator = Paginator(resultList, limit)
        resultList = paginator.page(number=page)
        result = {'count': count, 'list': list(resultList)}
        return result
