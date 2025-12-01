from apps.mainApp.models import GmLog
from utils.importmodules import *
from django.core.paginator import Paginator, Page


class LogService:
    @classmethod
    def logListPage(cls, username, time, page, limit):
        logList = GmLog.objects.all().values().order_by('-time')
        if username is not None and username != "":
            logList = logList.filter(username__icontains=username)
        if time is not None and time != "":
            logList = logList.filter(time__icontains=time)
        count = len(logList);
        paginator = Paginator(logList, limit)
        logList = paginator.page(number=page)
        for log in list(logList):
            log['time'] = log['time'].strftime("%Y-%m-%d %H:%M:%S")
        result = {'count': count, 'list': list(logList)}
        return result
