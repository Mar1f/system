from apps.mainApp.models import GmRole
from utils.importmodules import *
from django.core.paginator import Paginator, Page


class RoleService:
    @classmethod
    def roleListPage(cls, page, limit):
        roleList = GmRole.objects.all().values()
        count = len(roleList);
        paginator = Paginator(roleList, limit)
        roleList = paginator.page(number=page)
        result = {'count': count, 'list': list(roleList)}
        return result
