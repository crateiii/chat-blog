"""
数据模型定义
定义API接口的请求和响应数据结构
"""
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime


class Message(BaseModel):
    """聊天消息模型"""
    role: str = Field(..., description="消息角色: user或assistant")
    content: str = Field(..., description="消息内容")
    timestamp: Optional[datetime] = Field(default_factory=datetime.now, description="消息时间戳")


class ArticleInfo(BaseModel):
    """文章信息模型"""
    title: str = Field(..., description="文章标题")
    url: str = Field(..., description="文章链接")
    excerpt: str = Field(..., description="文章摘要")
    relevance_score: float = Field(..., description="相关度分数")


class ChatRequest(BaseModel):
    """聊天请求模型"""
    message: str = Field(..., min_length=1, max_length=2000, description="用户消息")
    session_id: Optional[str] = Field(None, description="会话ID，用于保持上下文")
    
    class Config:
        json_schema_extra = {
            "example": {
                "message": "介绍一下Python的异步编程",
                "session_id": "uuid-123-456"
            }
        }


class ChatResponse(BaseModel):
    """聊天响应模型"""
    answer: str = Field(..., description="AI回答")
    articles: List[ArticleInfo] = Field(default=[], description="相关文章列表")
    session_id: str = Field(..., description="会话ID")
    
    class Config:
        json_schema_extra = {
            "example": {
                "answer": "Python的异步编程主要基于asyncio库...",
                "articles": [
                    {
                        "title": "Python异步编程详解",
                        "url": "/articles/python-async",
                        "excerpt": "本文介绍Python异步编程的基础概念...",
                        "relevance_score": 0.95
                    }
                ],
                "session_id": "uuid-123-456"
            }
        }


class ArticleListResponse(BaseModel):
    """文章列表响应模型"""
    articles: List[dict] = Field(..., description="文章列表")
    total: int = Field(..., description="文章总数")


class ArticleUploadResponse(BaseModel):
    """文章上传响应模型"""
    success: bool = Field(..., description="是否成功")
    message: str = Field(..., description="响应消息")
    filename: str = Field(..., description="文件名")
