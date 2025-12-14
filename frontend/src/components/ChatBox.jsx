/**
 * 聊天框组件
 * 显示对话历史和消息列表
 */
import React from 'react';
import '../styles/ChatBox.css';

/**
 * 格式化时间戳
 */
const formatTime = (date) => {
  const hours = date.getHours().toString().padStart(2, '0');
  const minutes = date.getMinutes().toString().padStart(2, '0');
  return `${hours}:${minutes}`;
};

const ChatBox = ({ messages, articles, isLoading }) => {
  const messagesEndRef = React.useRef(null);

  // 自动滚动到底部
  React.useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages]);

  return (
    <div className="chat-box">
      <div className="messages-container">
        {messages.length === 0 && !isLoading && (
          <div className="welcome-message">
            <h2>👋 你好！</h2>
            <p>我是你的智能博客助手，可以帮你检索和解答博客中的问题。</p>
            <p>请在下方输入框中输入你的问题。</p>
          </div>
        )}

        {messages.map((msg, index) => (
          <div key={index} className={`message ${msg.role}`}>
            <div className="message-avatar">
              {msg.role === 'user' ? '👤' : '🤖'}
            </div>
            <div className="message-content">
              <div className="message-text">{msg.content}</div>
              <div className="message-time">{formatTime(msg.timestamp)}</div>
              
              {/* 如果是助手消息且有相关文章，显示文章链接 */}
              {msg.role === 'assistant' && msg.articles && msg.articles.length > 0 && (
                <div className="related-articles">
                  <div className="articles-title">📚 相关文章</div>
                  <div className="articles-list">
                    {msg.articles.map((article, idx) => (
                      <div key={idx} className="article-card">
                        <div className="article-header">
                          <h4 className="article-title">{article.title}</h4>
                          <span className="relevance-score">
                            相关度: {(article.relevance_score * 100).toFixed(0)}%
                          </span>
                        </div>
                        <p className="article-excerpt">{article.excerpt}</p>
                        <a 
                          href={article.url} 
                          className="article-link"
                          target="_blank"
                          rel="noopener noreferrer"
                        >
                          查看全文 →
                        </a>
                      </div>
                    ))}
                  </div>
                </div>
              )}
            </div>
          </div>
        ))}

        {isLoading && (
          <div className="message assistant">
            <div className="message-avatar">🤖</div>
            <div className="message-content">
              <div className="typing-indicator">
                <span></span>
                <span></span>
                <span></span>
              </div>
            </div>
          </div>
        )}

        <div ref={messagesEndRef} />
      </div>
    </div>
  );
};

export default ChatBox;
