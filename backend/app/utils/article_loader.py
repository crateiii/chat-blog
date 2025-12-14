"""
文章加载器模块
负责从文件系统加载和管理Markdown文章
"""
import os
import logging
from pathlib import Path
from typing import List, Dict
import markdown
from datetime import datetime

from app.config import settings

logger = logging.getLogger(__name__)


class ArticleLoader:
    """文章加载器类"""
    
    def __init__(self):
        """初始化文章加载器"""
        self.articles_dir = settings.articles_dir
        logger.info(f"文章目录: {self.articles_dir}")
    
    def get_all_articles(self) -> List[Path]:
        """
        获取所有文章文件路径
        
        Returns:
            文章路径列表
        """
        try:
            articles = list(self.articles_dir.glob("*.md"))
            logger.info(f"找到 {len(articles)} 篇文章")
            return articles
        except Exception as e:
            logger.error(f"获取文章列表失败: {e}")
            return []
    
    def get_article_metadata(self, file_path: Path) -> Dict:
        """
        获取文章元数据
        
        Args:
            file_path: 文章文件路径
            
        Returns:
            文章元数据字典
        """
        try:
            stat = file_path.stat()
            
            # 读取文章内容
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # 提取标题（第一个一级标题）
            lines = content.split('\n')
            title = file_path.stem
            for line in lines:
                if line.startswith('# '):
                    title = line.strip('# ').strip()
                    break
            
            # 生成摘要（前200个字符）
            # 移除Markdown标记
            plain_content = self._strip_markdown(content)
            excerpt = plain_content[:200].strip()
            if len(plain_content) > 200:
                excerpt += "..."
            
            return {
                'filename': file_path.name,
                'title': title,
                'excerpt': excerpt,
                'size': stat.st_size,
                'created_at': datetime.fromtimestamp(stat.st_ctime).isoformat(),
                'modified_at': datetime.fromtimestamp(stat.st_mtime).isoformat(),
            }
        
        except Exception as e:
            logger.error(f"获取文章元数据失败: {e}")
            return {}
    
    def read_article(self, filename: str) -> str:
        """
        读取文章内容
        
        Args:
            filename: 文件名
            
        Returns:
            文章内容
        """
        try:
            file_path = self.articles_dir / filename
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            logger.error(f"读取文章失败: {e}")
            return ""
    
    def save_article(self, filename: str, content: str) -> bool:
        """
        保存文章
        
        Args:
            filename: 文件名
            content: 文章内容
            
        Returns:
            是否成功
        """
        try:
            file_path = self.articles_dir / filename
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            logger.info(f"文章已保存: {filename}")
            return True
        except Exception as e:
            logger.error(f"保存文章失败: {e}")
            return False
    
    def delete_article(self, filename: str) -> bool:
        """
        删除文章
        
        Args:
            filename: 文件名
            
        Returns:
            是否成功
        """
        try:
            file_path = self.articles_dir / filename
            if file_path.exists():
                file_path.unlink()
                logger.info(f"文章已删除: {filename}")
                return True
            return False
        except Exception as e:
            logger.error(f"删除文章失败: {e}")
            return False
    
    def _strip_markdown(self, text: str) -> str:
        """
        移除Markdown标记
        
        Args:
            text: Markdown文本
            
        Returns:
            纯文本
        """
        # 转换为HTML再提取文本（简单处理）
        html = markdown.markdown(text)
        # 简单地移除HTML标签
        import re
        clean = re.compile('<.*?>')
        plain = re.sub(clean, '', html)
        return plain.strip()


# 创建全局文章加载器实例
article_loader = ArticleLoader()
