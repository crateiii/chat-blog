/**
 * 输入框组件
 * 用户消息输入区域
 */
import React, { useState } from 'react';
import '../styles/InputBox.css';

const InputBox = ({ onSendMessage, isLoading }) => {
  const [message, setMessage] = useState('');

  /**
   * 处理发送消息
   */
  const handleSend = () => {
    const trimmedMessage = message.trim();
    if (trimmedMessage && !isLoading) {
      onSendMessage(trimmedMessage);
      setMessage('');
    }
  };

  /**
   * 处理键盘事件
   */
  const handleKeyPress = (e) => {
    // Ctrl+Enter 或 Cmd+Enter 发送消息
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSend();
    }
  };

  return (
    <div className="input-box">
      <div className="input-container">
        <textarea
          className="message-input"
          placeholder="输入你的问题..."
          value={message}
          onChange={(e) => setMessage(e.target.value)}
          onKeyPress={handleKeyPress}
          disabled={isLoading}
          rows="3"
        />
        <button
          className="send-button"
          onClick={handleSend}
          disabled={!message.trim() || isLoading}
        >
          {isLoading ? '发送中...' : '发送'}
        </button>
      </div>
      <div className="input-hint">
        按 Enter 发送消息，Shift + Enter 换行
      </div>
    </div>
  );
};

export default InputBox;
