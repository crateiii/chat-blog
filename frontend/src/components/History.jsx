/**
 * 历史记录组件
 * 显示会话历史列表
 */
import React from 'react';
import '../styles/History.css';

const History = ({ sessions, currentSessionId, onSelectSession, onNewSession, onClearSession }) => {
  return (
    <div className="history-panel">
      <div className="history-header">
        <h3>💬 对话历史</h3>
        <button className="new-session-btn" onClick={onNewSession}>
          + 新对话
        </button>
      </div>
      
      <div className="sessions-list">
        {sessions.length === 0 ? (
          <div className="empty-sessions">
            <p>暂无历史记录</p>
          </div>
        ) : (
          sessions.map((session) => (
            <div
              key={session.id}
              className={`session-item ${session.id === currentSessionId ? 'active' : ''}`}
              onClick={() => onSelectSession(session.id)}
            >
              <div className="session-content">
                <div className="session-title">{session.title}</div>
                <div className="session-time">{session.time}</div>
              </div>
              <button
                className="clear-session-btn"
                onClick={(e) => {
                  e.stopPropagation();
                  onClearSession(session.id);
                }}
                title="清除此会话"
              >
                ×
              </button>
            </div>
          ))
        )}
      </div>
    </div>
  );
};

export default History;
