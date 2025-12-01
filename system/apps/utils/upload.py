"""
文件名: upload.py
描述: 文件上传处理模块，提供统一的文件上传功能
作者: 系统开发团队
创建时间: 2024年
版本: 1.0
功能: 
    - 文件上传处理
    - 文件命名管理
    - 文件路径管理
    - 文件存储管理
    - 错误处理和返回

主要函数:
    - upload_file(file, path, type): 文件上传主函数
    - get_file_name_random_date(): 生成日期+随机数文件名

参数说明:
    - file: 上传的文件对象
    - path: 子目录路径（如：images, videos等）
    - type: 命名方式（1=日期+随机数，2=UUID）

返回值格式:
    {
        'status': True/False,  # 上传状态
        'obje': 'file_path',   # 文件路径（成功时）
        'msg': 'error_msg'     # 错误信息（失败时）
    }

支持的文件类型:
    - 图片文件（jpg, png, gif等）
    - 视频文件（mp4, avi等）
    - 文档文件（pdf, doc等）
    - 其他文件类型

使用示例:
    result = upload_file(file_obj, 'images', 1)
    if result['status']:
        file_path = result['obje']
    else:
        print(result['msg'])
"""

"""
文件模块上传(图片,视频,文件)
1写入文件
2路径(提供子目录)----images
3名称命名
    3.1日期+时间+4位随机数 18位
    3.2uuid
"""
from utils.importmodules import *


def upload_file(file, path: str, type: int):
    """
    :param file: 1写入文件
    :param path:提供子目录
    :param type:命名方式
    :return:
    """
    # 定义返回的数据结构
    res = {'status': True}
    # 获取文件的名称
    new_name = ""
    if type == 1:
        new_name = get_file_name_random_date()
    elif type == 2:
        new_name = uuid.uuid4().hex
    # 拼接路径
    file_name = settings.MEDIA_ROOT + os.path.sep + path + os.path.sep + new_name + os.path.splitext(file.name)[1]
    try:
        f = open(file_name, 'wb')
        for i in file.chunks():
            f.write(i)
        f.close()
        # 返回文件名
        res['obje'] = os.path.sep + "upload" + os.path.sep + path + os.path.sep + new_name + \
                      os.path.splitext(file.name)[1]
    except Exception as e:
        res['status'] = False
        res['msg'] = "上传文件失败,具体原因:" + str(e)
    return JsonResponse(res)


def get_file_name_random_date():
    filename = datetime.now().strftime("%Y-%m-%d").replace("-", "")
    filename += str(random.randint(1000, 9999))
    return filename
