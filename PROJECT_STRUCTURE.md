# 📂 项目结构说明

本文档详细说明RAG个人博客系统的项目结构和各模块职责。

## 整体架构

```
rag-blog/
├── backend/                    # 后端服务（Python FastAPI）
├── frontend/                   # 前端应用（React + Vite）
├── .gitignore                  # Git忽略文件
├── README.md                   # 项目说明
├── DEPLOYMENT.md               # 部署文档
├── QUICKSTART.md               # 快速开始
└── PROJECT_STRUCTURE.md        # 本文件
```

## 后端结构（Backend）

```
backend/
├── app/                        # 应用主目录
│   ├── __init__.py            # 包初始化
│   ├── main.py                # 应用入口，FastAPI实例
│   ├── config.py              # 配置管理，环境变量读取
│   │
│   ├── api/                   # API路由层
│   │   ├── __init__.py
│   │   ├── chat.py           # 聊天接口
│   │   └── articles.py       # 文章管理接口
│   │
│   ├── models/                # 数据模型层
│   │   ├── __init__.py
│   │   └── schemas.py        # Pydantic数据模型
│   │
│   ├── services/              # 业务逻辑层
│   │   ├── __init__.py
│   │   ├── rag_service.py    # RAG核心服务
│   │   ├── vectordb_service.py  # 向量数据库服务
│   │   └── llm_service.py    # LLM调用服务
│   │
│   └── utils/                 # 工具函数层
│       ├── __init__.py
│       └── article_loader.py # 文章加载器
│
├── data/                      # 数据目录
│   ├── articles/             # 博客文章（Markdown）
│   │   ├── python-async-programming.md
│   │   ├── fastapi-best-practices.md
│   │   └── rag-introduction.md
│   └── vectordb/             # 向量数据库（ChromaDB）
│
├── requirements.txt           # Python依赖
├── .env.example              # 环境变量示例
├── .env                      # 环境变量（不提交）
├── setup.bat                 # Windows安装脚本
├── start.bat                 # Windows启动脚本
├── app.log                   # 应用日志
└── README.md                 # 后端说明文档
```

### 后端模块说明

#### 1. main.py - 应用入口
- FastAPI应用实例创建
- 中间件配置（CORS）
- 路由注册
- 生命周期管理
- 全局异常处理

#### 2. config.py - 配置管理
- 使用Pydantic Settings管理配置
- 从环境变量读取敏感信息
- 定义默认配置值
- 路径管理

#### 3. api/ - API路由层

**chat.py - 聊天接口**
- `POST /chat/`: 发送消息，接收AI回复
- `DELETE /session/{session_id}`: 清除会话
- `GET /sessions`: 获取会话列表
- 会话管理（内存存储）

**articles.py - 文章管理接口**
- `GET /articles/`: 获取文章列表
- `GET /articles/{filename}`: 获取单篇文章
- `POST /articles/upload`: 上传文章
- `DELETE /articles/{filename}`: 删除文章
- `POST /articles/reindex`: 重建索引

#### 4. models/schemas.py - 数据模型
- `Message`: 消息模型
- `ArticleInfo`: 文章信息
- `ChatRequest`: 聊天请求
- `ChatResponse`: 聊天响应
- `ArticleListResponse`: 文章列表响应
- `ArticleUploadResponse`: 上传响应

使用Pydantic进行数据验证和序列化。

#### 5. services/ - 业务逻辑层

**rag_service.py - RAG核心服务**
- `process_query()`: 处理用户查询
- `add_article()`: 添加文章到向量库
- `remove_article()`: 删除文章
- `_build_context()`: 构建上下文
- `_extract_article_info()`: 提取文章信息

**vectordb_service.py - 向量数据库服务**
- `add_documents()`: 添加文档
- `similarity_search()`: 相似度搜索
- `similarity_search_with_score()`: 带分数的搜索
- `delete_by_metadata()`: 按元数据删除
- `get_collection_count()`: 获取文档数量
- 使用ChromaDB实现持久化

**llm_service.py - LLM服务**
- `generate_response()`: 生成AI回复
- `summarize_text()`: 文本摘要
- 与OpenAI API交互
- 支持自定义base_url

#### 6. utils/article_loader.py - 文章加载器
- `get_all_articles()`: 获取所有文章
- `get_article_metadata()`: 获取文章元数据
- `read_article()`: 读取文章内容
- `save_article()`: 保存文章
- `delete_article()`: 删除文章

## 前端结构（Frontend）

```
frontend/
├── src/                       # 源代码目录
│   ├── components/           # React组件
│   │   ├── ChatBox.jsx      # 聊天框组件
│   │   ├── InputBox.jsx     # 输入框组件
│   │   └── History.jsx      # 历史记录组件
│   │
│   ├── pages/                # 页面组件
│   │   └── HomePage.jsx     # 主页面
│   │
│   ├── services/             # 服务层
│   │   └── api.js           # API调用封装
│   │
│   ├── styles/               # 样式文件
│   │   ├── App.css          # 全局样式
│   │   ├── HomePage.css     # 主页面样式
│   │   ├── ChatBox.css      # 聊天框样式
│   │   ├── InputBox.css     # 输入框样式
│   │   └── History.css      # 历史记录样式
│   │
│   ├── App.jsx               # 主应用组件
│   └── main.jsx              # 应用入口
│
├── index.html                # HTML模板
├── package.json              # Node.js依赖
├── vite.config.js            # Vite配置
├── start.bat                 # Windows启动脚本
└── README.md                 # 前端说明文档
```

### 前端模块说明

#### 1. main.jsx - 应用入口
- React应用挂载
- StrictMode包裹

#### 2. App.jsx - 主应用组件
- 路由配置（如果需要）
- 全局状态管理入口

#### 3. pages/HomePage.jsx - 主页面
- 整合所有子组件
- 状态管理：
  - messages: 消息列表
  - isLoading: 加载状态
  - sessionId: 会话ID
  - sessions: 会话列表
- 事件处理：
  - handleSendMessage: 发送消息
  - handleNewSession: 新建会话
  - handleSelectSession: 选择会话
  - handleClearSession: 清除会话
- localStorage持久化

#### 4. components/ - React组件

**ChatBox.jsx - 聊天框组件**
- 显示消息列表
- 区分用户/助手消息
- 显示相关文章卡片
- 自动滚动到底部
- 加载动画

**InputBox.jsx - 输入框组件**
- 多行文本输入
- Enter发送
- Shift+Enter换行
- 禁用状态管理

**History.jsx - 历史记录组件**
- 会话列表展示
- 新建会话按钮
- 切换会话
- 删除会话

#### 5. services/api.js - API服务
- Axios实例配置
- 请求/响应拦截器
- chatService: 聊天相关API
- articleService: 文章管理API

#### 6. styles/ - 样式文件
- 模块化CSS
- 每个组件对应一个样式文件
- 响应式设计
- 白色主题

## 数据流

### 1. 聊天流程

```
用户输入问题
    ↓
InputBox组件
    ↓
HomePage.handleSendMessage()
    ↓
api.chatService.sendMessage()
    ↓
后端 /api/v1/chat/
    ↓
rag_service.process_query()
    ↓ (并行执行)
    ├─→ vectordb_service.similarity_search()  # 向量检索
    └─→ llm_service.generate_response()       # LLM生成
    ↓
返回答案和相关文章
    ↓
HomePage更新messages
    ↓
ChatBox组件显示
```

### 2. 文章索引流程

```
上传Markdown文件
    ↓
POST /api/v1/articles/upload
    ↓
article_loader.save_article()
    ↓
rag_service.add_article()
    ↓
vectordb_service.add_documents()
    ↓ (步骤)
    ├─→ 文档分块 (RecursiveCharacterTextSplitter)
    ├─→ 向量化 (OpenAI Embeddings)
    └─→ 存储到ChromaDB
    ↓
持久化到 data/vectordb/
```

## 配置文件

### 后端配置

**requirements.txt** - Python依赖
```
fastapi
uvicorn
langchain
chromadb
openai
...
```

**.env** - 环境变量
```env
OPENAI_API_KEY=xxx
OPENAI_BASE_URL=xxx
OPENAI_MODEL=gpt-3.5-turbo
```

**config.py** - 应用配置
- API配置
- CORS配置
- LLM配置
- RAG参数
- 路径配置

### 前端配置

**package.json** - Node.js依赖
```json
{
  "dependencies": {
    "react": "^18.2.0",
    "axios": "^1.6.2",
    ...
  }
}
```

**vite.config.js** - Vite配置
- 开发服务器端口
- API代理配置
- 构建选项

## 设计模式和原则

### 后端

1. **分层架构**
   - API层：处理HTTP请求
   - Service层：业务逻辑
   - Utils层：工具函数

2. **依赖注入**
   - FastAPI的Depends系统
   - 全局服务实例

3. **单一职责**
   - 每个模块职责明确
   - 高内聚，低耦合

4. **配置分离**
   - 环境变量管理敏感信息
   - 配置与代码分离

### 前端

1. **组件化**
   - 功能组件
   - 可复用组件

2. **状态提升**
   - 状态在HomePage统一管理
   - 通过props传递

3. **关注点分离**
   - 组件负责展示
   - API服务负责数据
   - 样式独立文件

## 扩展建议

### 后端扩展

1. **用户认证**
   - 添加JWT认证
   - 用户权限管理

2. **数据库集成**
   - 使用PostgreSQL存储会话
   - SQLAlchemy ORM

3. **缓存层**
   - Redis缓存检索结果
   - 提升响应速度

4. **异步任务**
   - Celery处理文章索引
   - 后台定期更新

### 前端扩展

1. **路由系统**
   - React Router
   - 多页面支持

2. **状态管理**
   - Redux/Zustand
   - 复杂状态管理

3. **UI框架**
   - Ant Design/Material-UI
   - 更丰富的组件

4. **实时通信**
   - WebSocket
   - 实时消息推送

## 开发规范

### 代码风格

**Python**
- PEP 8规范
- 类型提示
- Docstring文档
- 中文注释

**JavaScript**
- ESLint规范
- JSDoc注释
- 模块化CSS
- 语义化命名

### 文档规范

- 每个模块有README
- 函数有详细注释
- 关键逻辑有说明
- 配置有示例

### Git规范

- 功能分支开发
- 有意义的commit message
- 不提交敏感信息（.env）
- 及时同步主分支

## 总结

本项目采用前后端分离的架构，后端使用FastAPI提供RESTful API，前端使用React构建现代化UI。通过清晰的分层和模块化设计，保证了代码的可维护性和可扩展性。

关键特点：
- 🏗️ 清晰的项目结构
- 📦 模块化设计
- 🔧 易于配置和扩展
- 📝 完善的文档
- 🎨 简洁的代码风格

希望这个结构说明能帮助你快速理解项目！
