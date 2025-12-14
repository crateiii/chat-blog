"""
FastAPI主应用
RAG个人博客后端服务
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import logging
from contextlib import asynccontextmanager

from app.config import settings
from app.api import chat, articles

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler('app.log', encoding='utf-8')
    ]
)

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """应用生命周期管理"""
    # 启动时执行
    logger.info("=" * 50)
    logger.info("RAG个人博客后端服务启动")
    logger.info(f"版本: {settings.api_version}")
    logger.info(f"文章目录: {settings.articles_dir}")
    logger.info(f"向量数据库目录: {settings.vectordb_dir}")
    logger.info("=" * 50)
    
    yield
    
    # 关闭时执行
    logger.info("RAG个人博客后端服务关闭")


# 创建FastAPI应用
app = FastAPI(
    title=settings.api_title,
    version=settings.api_version,
    description="基于RAG技术的智能博客问答系统",
    lifespan=lifespan
)

# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(chat.router, prefix=settings.api_prefix)
app.include_router(articles.router, prefix=settings.api_prefix)


@app.get("/")
async def root():
    """根路径"""
    return {
        "message": "RAG个人博客API",
        "version": settings.api_version,
        "docs": "/docs"
    }


@app.get("/health")
async def health_check():
    """健康检查"""
    from app.services.rag_service import rag_service
    
    article_count = rag_service.get_article_count()
    
    return {
        "status": "healthy",
        "version": settings.api_version,
        "article_count": article_count
    }


@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """全局异常处理"""
    logger.error(f"未处理的异常: {exc}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={
            "detail": "服务器内部错误",
            "message": str(exc)
        }
    )


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
