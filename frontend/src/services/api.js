/**
 * API服务模块
 * 封装所有后端API调用
 */
import axios from 'axios';

// 创建axios实例
const api = axios.create({
  baseURL: '/api/v1',
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// 请求拦截器
api.interceptors.request.use(
  (config) => {
    // 可以在这里添加token等
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// 响应拦截器
api.interceptors.response.use(
  (response) => {
    return response.data;
  },
  (error) => {
    console.error('API请求失败:', error);
    return Promise.reject(error);
  }
);

/**
 * 聊天服务
 */
export const chatService = {
  /**
   * 发送消息
   * @param {string} message - 用户消息
   * @param {string} sessionId - 会话ID
   * @returns {Promise} 聊天响应
   */
  sendMessage: (message, sessionId = null) => {
    return api.post('/chat/', {
      message,
      session_id: sessionId,
    });
  },

  /**
   * 清除会话
   * @param {string} sessionId - 会话ID
   * @returns {Promise}
   */
  clearSession: (sessionId) => {
    return api.delete(`/chat/session/${sessionId}`);
  },
};

/**
 * 文章服务
 */
export const articleService = {
  /**
   * 获取文章列表
   * @returns {Promise} 文章列表
   */
  getArticles: () => {
    return api.get('/articles/');
  },

  /**
   * 获取单篇文章
   * @param {string} filename - 文件名
   * @returns {Promise} 文章内容
   */
  getArticle: (filename) => {
    return api.get(`/articles/${filename}`);
  },

  /**
   * 上传文章
   * @param {File} file - 文件对象
   * @returns {Promise} 上传结果
   */
  uploadArticle: (file) => {
    const formData = new FormData();
    formData.append('file', file);
    
    return api.post('/articles/upload', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
  },

  /**
   * 删除文章
   * @param {string} filename - 文件名
   * @returns {Promise}
   */
  deleteArticle: (filename) => {
    return api.delete(`/articles/${filename}`);
  },

  /**
   * 重新索引文章
   * @returns {Promise}
   */
  reindexArticles: () => {
    return api.post('/articles/reindex');
  },
};

export default api;
