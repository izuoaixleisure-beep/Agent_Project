"""
为整个工程提供统一的绝对路径
"""
import os

def get_project_root() -> str:
    """
    获取工程所在的根目录
    :return: 字符串目录
    """
    # 当前文件的绝对路径
    current_file = os.path.abspath(__file__)
    #获取工程的根目录
    #上调一级
    current_dir = os.path.dirname(current_file)
    #再跳一级，文件根目录
    project_root = os.path.dirname(current_dir)
    return project_root

def get_abs_path(relative_path:str) -> str :
    """
    传递相对路径，得到绝对路径
    :param relative_path:相对路径 
    :return: 绝对路径
    """
    project_root = get_project_root()  #绝对路径
    return os.path.join(project_root, relative_path)   #拼接绝对和相对路径