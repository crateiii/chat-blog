"""
文章管理API路由
处理文章的增删改查操作
"""
from fastapi import APIRouter, HTTPException, UploadFile, File
from typing import List
import logging
from pathlib import Path

from app.models.schemas import ArticleListResponse, ArticleUploadResponse
from app.utils.article_loader import article_loader
from app.services.rag_service import rag_service
from app.config import settings

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/articles", tags=["文章管理"])


@router.get("/", response_model=ArticleListResponse)
async def get_articles():
    """
    获取所有文章列表
    
    Returns:
        文章列表
    """
    try:
        article_files = article_loader.get_all_articles()
        articles = []
        
        for file_path in article_files:
            metadata = article_loader.get_article_metadata(file_path)
            if metadata:
                articles.append(metadata)
        
        # 按修改时间倒序排序
        articles.sort(key=lambda x: x['modified_at'], reverse=True)
        
        logger.info(f"返回 {len(articles)} 篇文章")
        
        return ArticleListResponse(
            articles=articles,
            total=len(articles)
        )
    
    except Exception as e:
        logger.error(f"获取文章列表失败: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{filename}")
async def get_article(filename: str):
    """
    获取单篇文章内容
    
    Args:
        filename: 文件名
        
    Returns:
        文章内容
    """
    try:
        # 安全检查：防止路径遍历攻击
        if '..' in filename or '/' in filename or '\\' in filename:
            raise HTTPException(status_code=400, detail="非法的文件名")
        
        content = article_loader.read_article(filename)
        
        if not content:
            raise HTTPException(status_code=404, detail="文章不存在")
        
        file_path = settings.articles_dir / filename
        metadata = article_loader.get_article_metadata(file_path)
        
        return {
            "content": content,
            "metadata": metadata
        }
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"获取文章失败: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/upload", response_model=ArticleUploadResponse)
async def upload_article(file: UploadFile = File(...)):
    """
    上传新文章
    
    Args:
        file: 上传的文件
        
    Returns:
        上传结果
    """
    try:
        # 检查文件类型
        if not file.filename.endswith('.md'):
            raise HTTPException(status_code=400, detail="只支持Markdown文件（.md）")
        
        # 安全检查
        if '..' in file.filename or '/' in file.filename or '\\' in file.filename:
            raise HTTPException(status_code=400, detail="非法的文件名")
        
        # 读取文件内容
        content = await file.read()
        text_content = content.decode('utf-8')
        
        # 保存文章
        success = article_loader.save_article(file.filename, text_content)
        
        if not success:
            raise HTTPException(status_code=500, detail="保存文章失败")
        
        # 添加到向量数据库
        file_path = settings.articles_dir / file.filename
        rag_service.add_article(file_path)
        
        logger.info(f"文章上传成功: {file.filename}")
        
        return ArticleUploadResponse(
            success=True,
            message="文章上传成功",
            filename=file.filename
        )
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"上传文章失败: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{filename}")
async def delete_article(filename: str):
    """
    删除文章
    
    Args:
        filename: 文件名
    """
    try:
        # 安全检查
        if '..' in filename or '/' in filename or '\\' in filename:
            raise HTTPException(status_code=400, detail="非法的文件名")
        
        # 从向量数据库删除
        rag_service.remove_article(filename)
        
        # 从文件系统删除
        success = article_loader.delete_article(filename)
        
        if not success:
            raise HTTPException(status_code=404, detail="文章不存在")
        
        logger.info(f"文章删除成功: {filename}")
        
        return {"message": "文章删除成功"}
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"删除文章失败: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/reindex")
async def reindex_articles():
    """
    重新索引所有文章
    用于初始化或重建向量数据库
    """
    try:
        # 清空向量数据库
        rag_service.vectordb.clear_all()
        
        # 获取所有文章
        article_files = article_loader.get_all_articles()
        
        # 逐个添加到向量数据库
        success_count = 0
        for file_path in article_files:
            if rag_service.add_article(file_path):
                success_count += 1
        
        logger.info(f"重新索引完成，成功: {success_count}/{len(article_files)}")
        
        return {
            "message": "重新索引完成",
            "total": len(article_files),
            "success": success_count
        }
    
    except Exception as e:
        logger.error(f"重新索引失败: {e}")
        raise HTTPException(status_code=500, detail=str(e))
