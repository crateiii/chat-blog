"""
聊天API路由
处理用户的聊天请求
"""
from fastapi import APIRouter, HTTPException
from typing import Dict
import uuid
import logging

from app.models.schemas import ChatRequest, ChatResponse
from app.services.rag_service import rag_service

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/chat", tags=["聊天"])

# 会话存储（简单实现，生产环境应使用Redis等）
sessions: Dict[str, list] = {}


@router.post("/", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    聊天接口
    
    Args:
        request: 聊天请求
        
    Returns:
        聊天响应
    """
    try:
        # 生成或使用会话ID
        session_id = request.session_id or str(uuid.uuid4())
        
        # 获取会话历史
        if session_id not in sessions:
            sessions[session_id] = []
        
        session_history = sessions[session_id]
        
        # 处理查询
        answer, articles = rag_service.process_query(
            query=request.message,
            session_history=session_history
        )
        
        # 更新会话历史
        session_history.append({"role": "user", "content": request.message})
        session_history.append({"role": "assistant", "content": answer})
        
        # 限制会话历史长度（保留最近10条消息）
        if len(session_history) > 10:
            sessions[session_id] = session_history[-10:]
        
        logger.info(f"会话 {session_id} 处理完成")
        
        return ChatResponse(
            answer=answer,
            articles=articles,
            session_id=session_id
        )
    
    except Exception as e:
        logger.error(f"聊天请求处理失败: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/session/{session_id}")
async def clear_session(session_id: str):
    """
    清除会话历史
    
    Args:
        session_id: 会话ID
    """
    try:
        if session_id in sessions:
            del sessions[session_id]
            logger.info(f"会话 {session_id} 已清除")
        
        return {"message": "会话已清除"}
    
    except Exception as e:
        logger.error(f"清除会话失败: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/sessions")
async def get_sessions():
    """
    获取所有活跃会话
    
    Returns:
        会话列表
    """
    return {
        "sessions": list(sessions.keys()),
        "count": len(sessions)
    }
