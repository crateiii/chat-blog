/**
 * 主页面组件
 * 整合聊天框、输入框和历史记录
 */
import React, { useState, useEffect } from 'react';
import ChatBox from '../components/ChatBox';
import InputBox from '../components/InputBox';
import History from '../components/History';
import { chatService } from '../services/api';
import '../styles/HomePage.css';

const HomePage = () => {
  // 状态管理
  const [messages, setMessages] = useState([]);
  const [isLoading, setIsLoading] = useState(false);
  const [sessionId, setSessionId] = useState(null);
  const [sessions, setSessions] = useState([]);
  const [showHistory, setShowHistory] = useState(true);

  /**
   * 从localStorage加载会话历史
   */
  useEffect(() => {
    const savedSessions = localStorage.getItem('chatSessions');
    if (savedSessions) {
      try {
        const parsedSessions = JSON.parse(savedSessions);
        setSessions(parsedSessions);
      } catch (error) {
        console.error('加载会话历史失败:', error);
      }
    }
  }, []);

  /**
   * 保存会话到localStorage
   */
  const saveSessions = (updatedSessions) => {
    setSessions(updatedSessions);
    localStorage.setItem('chatSessions', JSON.stringify(updatedSessions));
  };

  /**
   * 处理发送消息
   */
  const handleSendMessage = async (message) => {
    // 添加用户消息
    const userMessage = {
      role: 'user',
      content: message,
      timestamp: new Date(),
    };
    
    setMessages((prev) => [...prev, userMessage]);
    setIsLoading(true);

    try {
      // 调用API
      const response = await chatService.sendMessage(message, sessionId);
      
      // 添加助手回复
      const assistantMessage = {
        role: 'assistant',
        content: response.answer,
        articles: response.articles,
        timestamp: new Date(),
      };
      
      setMessages((prev) => [...prev, assistantMessage]);
      
      // 更新或创建会话ID
      if (!sessionId) {
        setSessionId(response.session_id);
        
        // 创建新会话记录
        const newSession = {
          id: response.session_id,
          title: message.substring(0, 30) + (message.length > 30 ? '...' : ''),
          time: new Date().toLocaleString(),
          messages: [userMessage, assistantMessage],
        };
        
        saveSessions([newSession, ...sessions]);
      } else {
        // 更新现有会话
        const updatedSessions = sessions.map(s => 
          s.id === sessionId 
            ? { ...s, messages: [...messages, userMessage, assistantMessage] }
            : s
        );
        saveSessions(updatedSessions);
      }
    } catch (error) {
      console.error('发送消息失败:', error);
      
      // 显示错误消息
      const errorMessage = {
        role: 'assistant',
        content: '抱歉，发送消息时出现错误。请检查网络连接或稍后再试。',
        timestamp: new Date(),
      };
      
      setMessages((prev) => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  /**
   * 创建新会话
   */
  const handleNewSession = () => {
    setMessages([]);
    setSessionId(null);
  };

  /**
   * 选择会话
   */
  const handleSelectSession = (id) => {
    const session = sessions.find(s => s.id === id);
    if (session) {
      setMessages(session.messages || []);
      setSessionId(id);
    }
  };

  /**
   * 清除会话
   */
  const handleClearSession = async (id) => {
    try {
      // 从服务器清除会话
      await chatService.clearSession(id);
      
      // 从本地清除
      const updatedSessions = sessions.filter(s => s.id !== id);
      saveSessions(updatedSessions);
      
      // 如果清除的是当前会话，创建新会话
      if (id === sessionId) {
        handleNewSession();
      }
    } catch (error) {
      console.error('清除会话失败:', error);
    }
  };

  /**
   * 切换历史记录面板显示
   */
  const toggleHistory = () => {
    setShowHistory(!showHistory);
  };

  return (
    <div className="home-page">
      {/* 头部 */}
      <header className="header">
        <div className="header-left">
          <button className="menu-button" onClick={toggleHistory}>
            ☰
          </button>
          <div className="logo">
            <span className="logo-icon">🤖</span>
            <span className="logo-text">智能博客助手</span>
          </div>
        </div>
        <div className="header-right">
          <button className="new-chat-button" onClick={handleNewSession}>
            + 新对话
          </button>
        </div>
      </header>

      {/* 主内容区 */}
      <div className="main-content">
        {/* 历史记录侧边栏 */}
        {showHistory && (
          <aside className="sidebar">
            <History
              sessions={sessions}
              currentSessionId={sessionId}
              onSelectSession={handleSelectSession}
              onNewSession={handleNewSession}
              onClearSession={handleClearSession}
            />
          </aside>
        )}

        {/* 聊天区域 */}
        <main className="chat-area">
          <ChatBox
            messages={messages}
            isLoading={isLoading}
          />
          <InputBox
            onSendMessage={handleSendMessage}
            isLoading={isLoading}
          />
        </main>
      </div>
    </div>
  );
};

export default HomePage;
