# RAG博客前端

基于React和Vite构建的现代化前端应用。

## 技术栈

- **React 18**: 用户界面库
- **Vite**: 快速的前端构建工具
- **Axios**: HTTP客户端
- **CSS3**: 样式设计

## 功能特性

1. **智能对话**: 与AI助手进行自然语言对话
2. **历史记录**: 保存和管理对话历史
3. **相关文章推荐**: 显示与问题相关的博客文章
4. **响应式设计**: 支持桌面和移动设备
5. **简洁UI**: 白色主题，极简设计

## 项目结构

```
frontend/
├── src/
│   ├── components/       # React组件
│   │   ├── ChatBox.jsx   # 聊天框组件
│   │   ├── InputBox.jsx  # 输入框组件
│   │   └── History.jsx   # 历史记录组件
│   ├── pages/            # 页面组件
│   │   └── HomePage.jsx  # 主页面
│   ├── services/         # 服务层
│   │   └── api.js        # API调用封装
│   ├── styles/           # 样式文件
│   │   ├── App.css       # 全局样式
│   │   ├── HomePage.css  # 主页面样式
│   │   ├── ChatBox.css   # 聊天框样式
│   │   ├── InputBox.css  # 输入框样式
│   │   └── History.css   # 历史记录样式
│   ├── App.jsx           # 主应用组件
│   └── main.jsx          # 应用入口
├── index.html            # HTML模板
├── package.json          # 依赖配置
└── vite.config.js        # Vite配置
```

## 组件说明

### ChatBox组件
显示对话消息列表和相关文章：
- 消息气泡样式（用户/助手）
- 自动滚动到最新消息
- 相关文章卡片展示
- 加载动画

### InputBox组件
用户输入区域：
- 多行文本输入
- Enter发送，Shift+Enter换行
- 发送按钮禁用状态管理

### History组件
会话历史管理：
- 会话列表显示
- 新建会话
- 切换会话
- 删除会话

### HomePage组件
主页面，整合所有子组件：
- 状态管理（消息、会话、加载状态）
- API调用处理
- localStorage持久化

## API集成

前端通过`services/api.js`与后端通信：

```javascript
// 发送消息
chatService.sendMessage(message, sessionId)

// 获取文章列表
articleService.getArticles()

// 上传文章
articleService.uploadArticle(file)
```

## 样式设计

### 设计理念
- **极简主义**: 只保留必要的UI元素
- **白色主题**: 以白色为主色调，清爽简洁
- **响应式**: 适配各种屏幕尺寸
- **流畅动画**: 平滑的过渡效果

### 颜色方案
- 主色: `#3b82f6` (蓝色)
- 背景: `#ffffff` (白色)
- 文本: `#111827` (深灰)
- 边框: `#e5e7eb` (浅灰)
- 辅助色: `#f9fafb` (浅灰背景)

## 状态管理

使用React Hooks管理应用状态：
- `useState`: 本地状态
- `useEffect`: 副作用（数据加载、持久化）
- `useRef`: DOM引用（自动滚动）

## 数据持久化

使用localStorage保存会话历史：
```javascript
localStorage.setItem('chatSessions', JSON.stringify(sessions))
```

## 开发指南

### 代码规范
- 使用函数式组件和Hooks
- 组件和函数都有JSDoc注释
- CSS模块化，每个组件对应一个样式文件
- 使用语义化的类名

### 性能优化
- 组件按需加载
- 避免不必要的重渲染
- 使用CSS动画代替JS动画
- 图片和资源优化

## 浏览器兼容性

支持现代浏览器：
- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

## 注意事项

1. **API代理**: 开发环境通过Vite代理转发API请求到后端
2. **会话存储**: 会话历史保存在localStorage，清除浏览器数据会丢失
3. **错误处理**: 网络错误会显示友好的错误消息
4. **响应式**: 在移动设备上侧边栏可折叠
