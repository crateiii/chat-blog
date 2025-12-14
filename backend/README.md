# RAG博客后端服务

基于FastAPI和RAG技术的智能博客问答系统后端。

## 技术栈

- **FastAPI**: 现代化的Python Web框架
- **LangChain**: LLM应用开发框架
- **ChromaDB**: 向量数据库（支持持久化）
- **OpenAI API**: 大语言模型和向量化服务

## 核心功能

1. **智能问答**: 基于RAG技术，从博客文章中检索相关内容并生成回答
2. **向量检索**: 使用ChromaDB实现高效的语义搜索
3. **文章管理**: 支持文章的上传、删除和列表查看
4. **会话管理**: 保持对话上下文，支持多轮对话
5. **持久化存储**: 向量数据库持久化，无需重复向量化

## 项目结构

```
backend/
├── app/
│   ├── api/              # API路由
│   │   ├── chat.py       # 聊天接口
│   │   └── articles.py   # 文章管理接口
│   ├── models/           # 数据模型
│   │   └── schemas.py    # Pydantic模型
│   ├── services/         # 业务逻辑
│   │   ├── rag_service.py       # RAG核心服务
│   │   ├── vectordb_service.py  # 向量数据库服务
│   │   └── llm_service.py       # LLM服务
│   ├── utils/            # 工具函数
│   │   └── article_loader.py    # 文章加载器
│   ├── config.py         # 配置管理
│   └── main.py           # 主应用入口
├── data/
│   ├── articles/         # 博客文章存储（Markdown格式）
│   └── vectordb/         # 向量数据库持久化存储
├── requirements.txt      # Python依赖
└── .env.example         # 环境变量示例
```

## 模块说明

### services/rag_service.py
RAG核心服务，整合向量检索和LLM生成：
- `process_query()`: 处理用户查询，返回答案和相关文章
- `add_article()`: 添加文章到向量数据库
- `remove_article()`: 从向量数据库删除文章

### services/vectordb_service.py
向量数据库服务，基于ChromaDB：
- 使用持久化存储，数据保存在`data/vectordb/`目录
- 支持语义搜索和相似度计算
- 自动处理文档分割和向量化

### services/llm_service.py
LLM服务，与OpenAI API交互：
- 支持自定义base_url，可使用代理或兼容服务
- 基于检索到的上下文生成回答
- 支持多轮对话上下文

## API接口

### 聊天接口

**POST** `/api/v1/chat/`
```json
{
  "message": "用户问题",
  "session_id": "会话ID（可选）"
}
```

响应：
```json
{
  "answer": "AI回答",
  "articles": [
    {
      "title": "文章标题",
      "url": "/article/filename",
      "excerpt": "文章摘要",
      "relevance_score": 0.95
    }
  ],
  "session_id": "会话ID"
}
```

### 文章管理接口

- **GET** `/api/v1/articles/` - 获取文章列表
- **GET** `/api/v1/articles/{filename}` - 获取文章内容
- **POST** `/api/v1/articles/upload` - 上传文章
- **DELETE** `/api/v1/articles/{filename}` - 删除文章
- **POST** `/api/v1/articles/reindex` - 重新索引所有文章

## 配置说明

环境变量配置（`.env`文件）：

```env
# 必填
OPENAI_API_KEY=your-api-key-here

# 可选
OPENAI_BASE_URL=https://api.openai.com/v1
OPENAI_MODEL=gpt-3.5-turbo
EMBEDDING_MODEL=text-embedding-ada-002
```

## 开发指南

### 代码规范

- 遵循PEP 8规范
- 使用类型提示
- 函数和类都有详细的docstring
- 关键逻辑有中文注释
- 使用日志记录重要操作

### 日志

应用日志保存在`app.log`文件中，包含：
- 请求处理日志
- 错误和异常信息
- 向量检索和LLM调用信息

## 注意事项

1. **向量数据库持久化**: ChromaDB的数据存储在`data/vectordb/`目录，确保该目录有写权限
2. **API密钥安全**: 不要将`.env`文件提交到版本控制
3. **首次运行**: 需要调用`/api/v1/articles/reindex`接口初始化向量数据库
4. **性能优化**: 对于大量文章，建议合理设置`chunk_size`和`top_k`参数
