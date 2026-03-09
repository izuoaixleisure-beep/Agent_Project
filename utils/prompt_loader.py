from utils.config_handler import prompts_config
from utils.path_tool import get_abs_path
from utils.logger_handler import logger

def load_system_prompts():
    try:           #得到拼接系统提示词路径
        system_prompt_path = get_abs_path(prompts_config['main_prompt_path'])
    except KeyError as e:
        logger.error(f'[系统提示词]在yaml配置项中没有main_prompt_path配置项')
        raise e

    try:     #读取系统提示词文档
        return open(system_prompt_path,'r',encoding='utf-8').read()
    except Exception as e:
        logger.error(f'[系统提示词]解析系统提示词出错，{str(e)}')
        raise e

def load_rag_prompts():
    try:            #得到拼接rag总结提示词路径
        rag_prompt_path = get_abs_path(prompts_config['rag_summarize_prompt_path'])
    except KeyError as e:
        logger.error(f'[RAG总结提示词]在yaml配置项中没有rag_summarize_prompt_path配置项')
        raise e

    try:            #读取rag总结提示词文档
        return open(rag_prompt_path,'r',encoding='utf-8').read()
    except Exception as e:
        logger.error(f'[RAG总结提示词]解析RAG总结提示词出错，{str(e)}')
        raise e

def load_report_prompts():
    try:            #得到拼接报告提示词路径
        report_prompt_path = get_abs_path(prompts_config['report_prompt_path'])
    except KeyError as e:
        logger.error(f'[报告提示词]在yaml配置项中没有c配置项')
        raise e

    try:            #读取报告提示词文档
        return open(report_prompt_path,'r',encoding='utf-8').read()
    except Exception as e:
        logger.error(f'[报告提示词]解析报告提示词出错，{str(e)}')
        raise e

if __name__ == '__main__':
    print(load_system_prompts())