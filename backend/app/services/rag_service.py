"""
RAG（检索增强生成）服务模块
整合向量检索和LLM生成，实现智能问答
"""
import logging
from typing import List, Tuple
from pathlib import Path
import re

from langchain.schema import Document

from app.services.vectordb_service import vectordb_service
from app.services.llm_service import llm_service
from app.models.schemas import ArticleInfo
from app.config import settings

logger = logging.getLogger(__name__)


class RAGService:
    """RAG服务类"""
    
    def __init__(self):
        """初始化RAG服务"""
        self.vectordb = vectordb_service
        self.llm = llm_service
        logger.info("RAG服务初始化完成")
    
    def process_query(
        self,
        query: str,
        session_history: List[dict] = None
    ) -> Tuple[str, List[ArticleInfo]]:
        """
        处理用户查询
        
        Args:
            query: 用户查询
            session_history: 会话历史
            
        Returns:
            (回答, 相关文章列表)
        """
        try:
            # 1. 向量检索相关文档
            logger.info(f"开始处理查询: {query}")
            results = self.vectordb.similarity_search_with_score(query)
            
            if not results:
                logger.warning("未检索到相关文档")
                return "抱歉，我在博客中没有找到相关的内容。", []
            
            # 2. 构建上下文
            context = self._build_context(results)
            
            # 3. 生成回答
            answer = self.llm.generate_response(
                user_message=query,
                context=context,
                chat_history=session_history
            )
            
            # 4. 提取相关文章信息
            articles = self._extract_article_info(results)
            
            logger.info(f"查询处理完成，返回 {len(articles)} 篇相关文章")
            return answer, articles
        
        except Exception as e:
            logger.error(f"处理查询失败: {e}")
            return f"抱歉，处理您的问题时出现了错误: {str(e)}", []
    
    def _build_context(self, results: List[Tuple[Document, float]]) -> str:
        """
        构建上下文字符串
        
        Args:
            results: 检索结果（文档, 分数）列表
            
        Returns:
            格式化的上下文字符串
        """
        context_parts = []
        
        for i, (doc, score) in enumerate(results, 1):
            # 获取元数据
            source = doc.metadata.get('source', '未知来源')
            title = doc.metadata.get('title', '未命名文章')
            
            # 格式化文档内容
            context_parts.append(
                f"[文章{i}] {title}\n"
                f"相关度: {score:.2f}\n"
                f"内容片段:\n{doc.page_content}\n"
            )
        
        return "\n---\n".join(context_parts)
    
    def _extract_article_info(
        self,
        results: List[Tuple[Document, float]]
    ) -> List[ArticleInfo]:
        """
        从检索结果中提取文章信息
        
        Args:
            results: 检索结果
            
        Returns:
            文章信息列表
        """
        articles_dict = {}  # 使用字典去重
        
        for doc, score in results:
            source = doc.metadata.get('source', '')
            title = doc.metadata.get('title', '未命名文章')
            
            # 如果已存在同一文章，保留更高的相关度分数
            if source in articles_dict:
                if score > articles_dict[source]['score']:
                    articles_dict[source]['score'] = score
                    articles_dict[source]['excerpt'] = doc.page_content[:200]
            else:
                # 生成文章URL
                filename = Path(source).stem if source else title
                url = f"/article/{filename}"
                
                # 生成摘要
                excerpt = doc.page_content[:200].strip()
                if len(doc.page_content) > 200:
                    excerpt += "..."
                
                articles_dict[source] = {
                    'title': title,
                    'url': url,
                    'excerpt': excerpt,
                    'score': score
                }
        
        # 转换为ArticleInfo列表并按相关度排序
        articles = [
            ArticleInfo(
                title=info['title'],
                url=info['url'],
                excerpt=info['excerpt'],
                relevance_score=float(info['score'])
            )
            for info in articles_dict.values()
        ]
        
        # 按相关度分数降序排序
        articles.sort(key=lambda x: x.relevance_score, reverse=True)
        
        return articles[:5]  # 最多返回5篇文章
    
    def add_article(self, file_path: Path) -> bool:
        """
        添加文章到向量数据库
        
        Args:
            file_path: 文章文件路径
            
        Returns:
            是否成功
        """
        try:
            # 读取文章内容
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # 提取标题（假设第一行是标题）
            lines = content.split('\n')
            title = lines[0].strip('#').strip() if lines else file_path.stem
            
            # 创建文档对象
            doc = Document(
                page_content=content,
                metadata={
                    'source': str(file_path),
                    'title': title,
                    'filename': file_path.name
                }
            )
            
            # 添加到向量数据库
            self.vectordb.add_documents([doc])
            logger.info(f"文章已添加: {title}")
            
            return True
        
        except Exception as e:
            logger.error(f"添加文章失败: {e}")
            return False
    
    def remove_article(self, filename: str) -> bool:
        """
        从向量数据库中删除文章
        
        Args:
            filename: 文件名
            
        Returns:
            是否成功
        """
        try:
            self.vectordb.delete_by_metadata({'filename': filename})
            logger.info(f"文章已删除: {filename}")
            return True
        except Exception as e:
            logger.error(f"删除文章失败: {e}")
            return False
    
    def get_article_count(self) -> int:
        """
        获取文章数量
        
        Returns:
            文章数量
        """
        return self.vectordb.get_collection_count()


# 创建全局RAG服务实例
rag_service = RAGService()
