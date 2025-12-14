"""
配置管理模块
用于管理应用的所有配置项，包括环境变量的读取
"""
import os
from pathlib import Path
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """应用配置类"""
    
    # API配置
    api_title: str = "RAG个人博客API"
    api_version: str = "1.0.0"
    api_prefix: str = "/api/v1"
    
    # CORS配置
    cors_origins: list = ["http://localhost:3000", "http://localhost:5173", "http://127.0.0.1:3000", "http://127.0.0.1:5173"]
    
    # LLM配置 - 通过环境变量配置
    openai_api_key: str
    openai_base_url: Optional[str] = None
    openai_model: str = "gpt-3.5-turbo"
    embedding_model: str = "text-embedding-ada-002"
    
    # RAG配置
    chunk_size: int = 1000
    chunk_overlap: int = 200
    top_k: int = 5  # 检索返回的文档数量
    
    # 路径配置
    base_dir: Path = Path(__file__).parent.parent
    data_dir: Path = base_dir / "data"
    articles_dir: Path = data_dir / "articles"
    vectordb_dir: Path = data_dir / "vectordb"
    
    # 向量数据库配置
    collection_name: str = "blog_articles"
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


# 创建全局配置实例
settings = Settings()

# 确保必要的目录存在
settings.articles_dir.mkdir(parents=True, exist_ok=True)
settings.vectordb_dir.mkdir(parents=True, exist_ok=True)
