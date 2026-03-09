from abc import ABC, abstractmethod
from typing import Optional
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_core.embeddings import Embeddings
from langchain_core.language_models import BaseChatModel
from langchain_community.chat_models.tongyi import ChatTongyi
from utils.config_handler import rag_config

class BaseModelFactory(ABC):
    # 继承ABC成为抽象基类。抽象类不能直接实例化，只能被子类继承。
    @abstractmethod
    # 用 @abstractmethod 装饰 generator 方法，标记为「抽象方」所有继承 BaseModelFactory 的子类，必须实现这个方法
    def generator(self) -> Optional[Embeddings | BaseChatModel]:
        pass
class ChatModelFactory(BaseModelFactory):
    def generator(self) -> Optional[Embeddings | BaseChatModel]:
        return ChatTongyi(model=rag_config['chat_model_name'])

class EmbeddingsFactory(BaseModelFactory):
    def generator(self) -> Optional[Embeddings | BaseChatModel]:
        return DashScopeEmbeddings(model=rag_config['embedding_model_name'])

chat_model = ChatModelFactory().generator()
embed_model = EmbeddingsFactory().generator()