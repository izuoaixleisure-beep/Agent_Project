import logging,os
from datetime import datetime
from utils.path_tool import get_abs_path

#日志保存的根目录
LOG_ROOT = get_abs_path('logs')

#确保日志的目录存在
os.makedirs(LOG_ROOT,exist_ok=True)   #如果不存在日志就创建

#日志的格式配置
DEFAULT_LOG_FORMAT = logging.Formatter(
    '%(asctime)s - %(name)s - %(levelname)s -%(filename)s:%(lineno)d - %(message)s'
    # 时间            名字          级别          文件名     文件中的哪一行     日志正文
)
def get_logger(
        name:str = 'agent',   #日志名字
        console_level:int = logging.INFO,   #默认级别
        file_level:int = logging.DEBUG,    #文件级别
        log_file  = None
)->logging.Logger:
    logger = logging.getLogger(name)    #获取/创建日志器
    logger.setLevel(logging.DEBUG)        #设置日志器基础级别

    #避免重复添加handler
    if logger.handlers:  #检查是否已有handler：如果有，直接返回
        return logger

    #控制台Handler
    console_handler = logging.StreamHandler()   #创建控制台处理器
    console_handler.setLevel(console_level)    # 设置控制台日志级别
    console_handler.setFormatter(DEFAULT_LOG_FORMAT)   #设置控制台日志格式

    logger.addHandler(console_handler)   #添加控制台处理器到日志器

    #文件Handler
    if not log_file:  #日志文件的存放路径    判断是否自定义日志文件
        log_file = os.path.join(LOG_ROOT,f'{name}_{datetime.now().strftime("%Y%m%d")}.log')

    file_handler = logging.FileHandler(log_file,encoding='utf-8')    #创建文件处理器
    file_handler.setLevel(file_level)    #设置文件日志级别
    file_handler.setFormatter(DEFAULT_LOG_FORMAT)   #设置文件日志格式
    logger.addHandler(file_handler)    #添加文件处理器到日志器
    return logger

#快捷获取日志器
logger = get_logger()