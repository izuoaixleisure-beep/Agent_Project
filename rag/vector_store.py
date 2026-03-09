from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from utils.config_handler import chroma_config
from model.factory import chat_model,embed_model
from utils.file_handler import pdf_loader, txt_loader, listdir_with_allowed_type, get_file_md5_hex
from utils.path_tool import get_abs_path
import os
from utils.logger_handler import logger

class VectorStoreService:
    def __init__(self):
        self.vector_store = Chroma(
            collection_name=chroma_config['collection_name'],
            embedding_function=embed_model,
            persist_directory=get_abs_path(chroma_config['persist_directory'])   #知识库存储路径
        )
        self.spliter = RecursiveCharacterTextSplitter(
            chunk_size=chroma_config['chunk_size'],
            chunk_overlap=chroma_config['chunk_overlap'],
            separators=chroma_config['separators'],
            length_function=len
        )
    def get_retriever(self):
        return self.vector_store.as_retriever(search_kwargs={'k':chroma_config['k']})

    def load_document(self):
        """
        从数据文件夹内读取文件，转为向量存入数据库
        计算文件的MD5并且去重
        :return:
        """
        def check_md5_hex(md5_for_check:str):
            if not os.path.exists(get_abs_path(chroma_config['md5_hex_store'])):
                #没有文件 创建文件  没有文件肯定没处理过这个数据，因为文件里没有
                open(get_abs_path(chroma_config['md5_hex_store']), 'w',encoding='utf-8').close()
                return False
            with open(get_abs_path(chroma_config['md5_hex_store']),'r',encoding='utf-8') as f:
                for line in f.readlines():
                    line = line.strip()
                    if line == md5_for_check:
                        return True   #读到相同的了 说明MD5处理过
                return False   #读文件但没读到内容 说明没处理过MD5

        def save_md5_hex(md5_for_check:str):  #存MD5
            with open(get_abs_path(chroma_config['md5_hex_store']),'a',encoding='utf-8') as f:
                f.write(md5_for_check + '\n')

        def get_file_document(read_path:str):  #文件分割
            if read_path.endswith('.txt'):
                return txt_loader(read_path)
            if read_path.endswith('.pdf'):
                return pdf_loader(read_path)
            return []   #不是上面两种返回空的，说明没有

        allowed_files_path = listdir_with_allowed_type(     #得到可以处理的文件
            get_abs_path(chroma_config['data_path']),
            tuple(chroma_config['allow_knowledge_file_type'])
        )

        for path in allowed_files_path:
            #获取文件的MD5
            md5_hex = get_file_md5_hex(path)
            if check_md5_hex(md5_hex):
                logger.info(f'[加载知识库]{path}内容已经存在知识库内，跳过')
                continue  #跳过本次循环，下面的代码不对这个文件处理，处理下一个
            try:  #如果没有检查到，先读取
                documents:list[Document] = get_file_document(path)
                if not documents:
                    logger.warn(f'[加载知识库]{path}内没有有效文本内容，跳过')
                    continue    #空内容跳过此文件
                #再分割
                split_document:list[Document] = self.spliter.split_documents(documents)
                if not split_document:
                    logger.warn(f'[加载知识库]{path}分片后没有有效文本内容，跳过')
                    continue
                #将分割好的内容存入向量库中
                self.vector_store.add_documents(split_document)
                #将算好的md5_hex二进制字符串存入对应的md5文件中
                save_md5_hex(md5_hex)
                logger.info(f'[加载知识库]{path}内容加载成功')
            except Exception as e:
                #exc_info=True会记录详细的报错堆栈，为False仅记录报错信息本身
                logger.error(f'[加载知识库]{path}加载失败:{str(e)}',exc_info=True)
                continue


if __name__ == '__main__':
    vs = VectorStoreService()

    vs.load_document()

    retriever = vs.get_retriever()

    res = retriever.invoke("迷路")
    for r in res:
        print(r.page_content)
        print("-"*20)


