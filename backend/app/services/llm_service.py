"""
LLM服务模块
负责与第三方LLM API交互
"""
from openai import OpenAI
from typing import List, Dict
import logging

from app.config import settings

logger = logging.getLogger(__name__)


class LLMService:
    """LLM服务类"""
    
    def __init__(self):
        """初始化LLM服务"""
        # 初始化OpenAI客户端
        client_kwargs = {
            "api_key": settings.openai_api_key,
        }
        
        # 如果配置了自定义base_url，则使用
        if settings.openai_base_url:
            client_kwargs["base_url"] = settings.openai_base_url
        
        self.client = OpenAI(**client_kwargs)
        self.model = settings.openai_model
        
        logger.info(f"LLM服务初始化完成，使用模型: {self.model}")
    
    def generate_response(
        self,
        user_message: str,
        context: str,
        chat_history: List[Dict[str, str]] = None
    ) -> str:
        """
        生成回复
        
        Args:
            user_message: 用户消息
            context: 检索到的上下文
            chat_history: 聊天历史
            
        Returns:
            AI生成的回复
        """
        try:
            # 构建系统提示词
            system_prompt = """你是一个专业的博客助手，负责根据用户的问题和提供的博客文章内容来回答问题。

你的任务：
1. 仔细阅读提供的上下文（博客文章片段）
2. 基于这些内容回答用户的问题
3. 如果上下文中没有相关信息，请诚实地告知用户
4. 回答要准确、清晰、友好
5. 可以适当引用原文，但要用自己的话总结

注意：
- 保持专业和礼貌
- 不要编造不存在的信息
- 如果不确定，可以建议用户查看具体的文章"""

            # 构建用户消息
            user_prompt = f"""基于以下博客文章内容回答问题：

上下文信息：
{context}

用户问题：{user_message}

请基于上述上下文回答用户的问题。如果上下文中没有足够的信息，请告诉用户。"""

            # 构建消息列表
            messages = [{"role": "system", "content": system_prompt}]
            
            # 添加聊天历史（如果有）
            if chat_history:
                messages.extend(chat_history[-5:])  # 只保留最近5轮对话
            
            # 添加当前用户消息
            messages.append({"role": "user", "content": user_prompt})
            
            # 调用LLM
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.7,
                max_tokens=1000,
            )
            
            answer = response.choices[0].message.content
            logger.info(f"LLM响应成功，token使用: {response.usage.total_tokens}")
            
            return answer
        
        except Exception as e:
            logger.error(f"LLM生成回复失败: {e}")
            raise
    
    def summarize_text(self, text: str, max_length: int = 200) -> str:
        """
        文本摘要
        
        Args:
            text: 原始文本
            max_length: 最大摘要长度
            
        Returns:
            文本摘要
        """
        try:
            prompt = f"请将以下文本总结为不超过{max_length}字的摘要：\n\n{text[:2000]}"
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "你是一个专业的文本摘要助手。"},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.5,
                max_tokens=300,
            )
            
            summary = response.choices[0].message.content
            return summary
        
        except Exception as e:
            logger.error(f"文本摘要失败: {e}")
            # 如果摘要失败，返回截断的原文
            return text[:max_length] + "..."


# 创建全局LLM服务实例
llm_service = LLMService()
