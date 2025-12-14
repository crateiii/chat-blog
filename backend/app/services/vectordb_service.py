"""
向量数据库服务模块
使用ChromaDB实现持久化的向量存储和检索
"""
import chromadb
from chromadb.config import Settings as ChromaSettings
from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.schema import Document
from typing import List, Optional
import logging
from pathlib import Path

from app.config import settings

logger = logging.getLogger(__name__)


class VectorDBService:
    """向量数据库服务类"""
    
    def __init__(self):
        """初始化向量数据库服务"""
        self.embeddings = OpenAIEmbeddings(
            openai_api_key=settings.openai_api_key,
            openai_api_base=settings.openai_base_url,
            model=settings.embedding_model
        )
        
        # 初始化ChromaDB客户端，使用持久化存储
        self.client = chromadb.PersistentClient(
            path=str(settings.vectordb_dir),
            settings=ChromaSettings(
                anonymized_telemetry=False,
                allow_reset=True
            )
        )
        
        # 初始化或加载向量存储
        self.vectorstore = Chroma(
            client=self.client,
            collection_name=settings.collection_name,
            embedding_function=self.embeddings,
            persist_directory=str(settings.vectordb_dir)
        )
        
        logger.info(f"向量数据库初始化完成，存储路径: {settings.vectordb_dir}")
    
    def add_documents(self, documents: List[Document]) -> List[str]:
        """
        添加文档到向量数据库
        
        Args:
            documents: 文档列表
            
        Returns:
            添加的文档ID列表
        """
        try:
            # 分割文档
            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=settings.chunk_size,
                chunk_overlap=settings.chunk_overlap,
                length_function=len,
            )
            
            splits = text_splitter.split_documents(documents)
            logger.info(f"文档分割完成，共 {len(splits)} 个片段")
            
            # 添加到向量存储
            ids = self.vectorstore.add_documents(splits)
            logger.info(f"成功添加 {len(ids)} 个文档片段到向量数据库")
            
            return ids
        except Exception as e:
            logger.error(f"添加文档到向量数据库失败: {e}")
            raise
    
    def similarity_search(self, query: str, k: int = None) -> List[Document]:
        """
        相似度搜索
        
        Args:
            query: 查询文本
            k: 返回的文档数量
            
        Returns:
            相关文档列表
        """
        try:
            k = k or settings.top_k
            results = self.vectorstore.similarity_search(query, k=k)
            logger.info(f"检索到 {len(results)} 个相关文档")
            return results
        except Exception as e:
            logger.error(f"相似度搜索失败: {e}")
            return []
    
    def similarity_search_with_score(self, query: str, k: int = None) -> List[tuple]:
        """
        带分数的相似度搜索
        
        Args:
            query: 查询文本
            k: 返回的文档数量
            
        Returns:
            (文档, 分数)元组列表
        """
        try:
            k = k or settings.top_k
            results = self.vectorstore.similarity_search_with_score(query, k=k)
            logger.info(f"检索到 {len(results)} 个相关文档（带分数）")
            return results
        except Exception as e:
            logger.error(f"相似度搜索失败: {e}")
            return []
    
    def delete_by_metadata(self, metadata_filter: dict):
        """
        根据元数据删除文档
        
        Args:
            metadata_filter: 元数据过滤条件
        """
        try:
            collection = self.client.get_collection(settings.collection_name)
            # 查询符合条件的文档ID
            results = collection.get(where=metadata_filter)
            if results and results['ids']:
                collection.delete(ids=results['ids'])
                logger.info(f"删除了 {len(results['ids'])} 个文档")
        except Exception as e:
            logger.error(f"删除文档失败: {e}")
            raise
    
    def get_collection_count(self) -> int:
        """
        获取向量数据库中的文档数量
        
        Returns:
            文档数量
        """
        try:
            collection = self.client.get_collection(settings.collection_name)
            return collection.count()
        except Exception as e:
            logger.error(f"获取文档数量失败: {e}")
            return 0
    
    def clear_all(self):
        """清空向量数据库"""
        try:
            self.client.delete_collection(settings.collection_name)
            # 重新创建collection
            self.vectorstore = Chroma(
                client=self.client,
                collection_name=settings.collection_name,
                embedding_function=self.embeddings,
                persist_directory=str(settings.vectordb_dir)
            )
            logger.info("向量数据库已清空")
        except Exception as e:
            logger.error(f"清空向量数据库失败: {e}")
            raise


# 创建全局向量数据库服务实例
vectordb_service = VectorDBService()
