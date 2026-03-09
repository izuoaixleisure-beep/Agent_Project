import os,hashlib
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_core.documents import Document
from utils.logger_handler import logger


def get_file_md5_hex(filepath:str):
    """
    获取文件的md5的十六进制字符串
    :param filepath: 文件路径
    :return: md5_hex(十六进制的MD5文件）
    """
    if not os.path.exists(filepath):    #传入的文件路径的文件不存在，返回错误日志
        logger.error(f"[md5计算]:文件 {filepath}不存在")
        return
    if not os.path.isfile(filepath):    #传入的文件路径不是不是文件，返回错误日志
        logger.error(f"[md5计算]:路径 {filepath}不是文件")
        return
    md5_obj = hashlib.md5()   #得到md5哈希对象
    chunk_size = 4096   #4KB分片，避免文件过大爆内存
    try:
        with open(filepath, "rb") as f:   #必须二进制读取
            while chunk := f.read(chunk_size):       #:=  把右边的赋值给chunk并作while计算（一步）
                md5_obj.update(chunk)     #按照大小分片读取文件赋值给chunk，并逐步更新MD5计算结果
            md5_hex = md5_obj.hexdigest()    #转16进制
            return md5_hex   #得到计算好的字符串
    except Exception as e:
        logger.error(f'计算文件{filepath}失败，{str(e)}')
        return None

def listdir_with_allowed_type(path:str,allowed_types:tuple[str]):
    """
    返回文件夹内的文件列表（允许的文件后缀）
    :param path:文件夹路径
    :param allowed_types:允许的文件类型
    :return:tuple(files) 文件列表（转元组不允许修改）
    """
    files = []
    if not os.path.isdir(path):     #判断是否为文件夹
        logger.error(f'[文件列表]:传入的{path}不是文件夹')
        return allowed_types
    for f in os.listdir(path):  #列出文件夹里面的文件(f)
        if f.endswith(allowed_types):    #判断文件的扩展名是否被允许
            files.append(os.path.join(path, f))   #组装文件路径
    return tuple(files)

def pdf_loader(filepath:str,password=None) -> list[Document]:
    return PyPDFLoader(filepath, password).load()

def txt_loader(filepath:str) -> list[Document]:
    return TextLoader(filepath,encoding='utf-8').load()

