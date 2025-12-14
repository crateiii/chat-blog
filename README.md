# 🤖 RAG个人博客系统

基于RAG（检索增强生成）技术的智能博客问答系统。用户通过对话框与AI助手交互，系统自动检索相关博客文章并生成回答。

> **🚀 首次使用？** 请先阅读 [START_HERE.md](./START_HERE.md) 快速入门指南！
> 
> **⚡ 快速部署？** 查看 [QUICKSTART.md](./QUICKSTART.md) 5分钟部署指南！
> 
> **📚 查找文档？** 访问 [INDEX.md](./INDEX.md) 文档导航索引！

## ✨ 特性

- **智能问答**: 基于RAG技术，从博客文章中检索相关内容并生成准确回答
- **向量检索**: 使用ChromaDB实现高效的语义搜索，支持持久化存储
- **相关文章推荐**: 自动推荐与问题相关的博客文章，附带相关度分数
- **会话管理**: 支持多轮对话，保持上下文连贯性
- **极简UI**: 白色主题，只保留LOGO、历史记录和对话框等必要元素
- **响应式设计**: 完美支持桌面和移动设备

## 🏗️ 技术架构

### 后端
- **框架**: FastAPI
- **LLM集成**: OpenAI API（支持自定义base_url）
- **向量数据库**: ChromaDB（持久化存储）
- **RAG框架**: LangChain
- **文档格式**: Markdown

### 前端
- **框架**: React 18
- **构建工具**: Vite
- **HTTP客户端**: Axios
- **样式**: 纯CSS3

## 📁 项目结构

```
rag-blog/
├── backend/                # 后端服务
│   ├── app/
│   │   ├── api/           # API路由
│   │   ├── models/        # 数据模型
│   │   ├── services/      # 业务逻辑
│   │   ├── utils/         # 工具函数
│   │   ├── config.py      # 配置管理
│   │   └── main.py        # 应用入口
│   ├── data/
│   │   ├── articles/      # 博客文章（Markdown）
│   │   └── vectordb/      # 向量数据库存储
│   ├── requirements.txt
│   └── README.md
│
├── frontend/               # 前端应用
│   ├── src/
│   │   ├── components/    # React组件
│   │   ├── pages/         # 页面组件
│   │   ├── services/      # API服务
│   │   └── styles/        # 样式文件
│   ├── package.json
│   └── README.md
│
├── DEPLOYMENT.md          # 部署文档
└── README.md             # 项目说明
```

## 🚀 快速开始

详细的部署步骤请参考 [DEPLOYMENT.md](./DEPLOYMENT.md)

### 前置要求

- Python 3.9+
- Node.js 16+
- OpenAI API密钥（或兼容的API服务）

### 快速启动

1. **克隆项目**
```bash
git clone <repository-url>
cd rag-blog
```

2. **配置后端**
```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
cp .env.example .env
# 编辑.env文件，填入你的API密钥
```

3. **启动后端**
```bash
python -m app.main
# 后端运行在 http://localhost:8000
```

4. **配置前端**
```bash
cd frontend
npm install
```

5. **启动前端**
```bash
npm run dev
# 前端运行在 http://localhost:3000
```

6. **初始化向量数据库**

访问 `http://localhost:8000/docs` 调用 `/api/v1/articles/reindex` 接口

## 📖 使用说明

### 添加博客文章

1. 将Markdown格式的文章放入 `backend/data/articles/` 目录
2. 调用重新索引接口：
```bash
curl -X POST http://localhost:8000/api/v1/articles/reindex
```

### 与AI对话

1. 打开前端应用 http://localhost:3000
2. 在输入框中输入问题
3. AI助手会基于博客内容回答问题
4. 点击相关文章链接查看原文

### 管理会话

- **新建会话**: 点击右上角"新对话"按钮
- **切换会话**: 在左侧历史记录中选择
- **删除会话**: 点击会话项右侧的×按钮

## 🔧 配置说明

### 环境变量

在 `backend/.env` 文件中配置：

```env
# 必填：OpenAI API密钥
OPENAI_API_KEY=your-api-key-here

# 可选：自定义API地址
OPENAI_BASE_URL=https://api.openai.com/v1

# 可选：模型配置
OPENAI_MODEL=gpt-3.5-turbo
EMBEDDING_MODEL=text-embedding-ada-002
```

### RAG参数调整

在 `backend/app/config.py` 中可调整：

- `chunk_size`: 文档分块大小（默认1000）
- `chunk_overlap`: 分块重叠大小（默认200）
- `top_k`: 检索返回的文档数量（默认5）

## 🎯 核心功能

### RAG工作流程

1. **文档处理**: 将Markdown文章分块并向量化
2. **向量存储**: 向量和元数据持久化到ChromaDB
3. **语义检索**: 用户查询转换为向量，检索相关文档
4. **上下文构建**: 将检索到的文档作为上下文
5. **生成回答**: LLM基于上下文生成回答
6. **文章推荐**: 返回相关度最高的文章链接

### 向量数据库持久化

- 向量数据存储在 `backend/data/vectordb/` 目录
- 只需在首次添加文章时向量化
- 重启服务后无需重新向量化
- 支持增量添加和删除文章

## 🖥️ 适用平台

- ✅ Windows 11
- ✅ Windows 10
- ✅ macOS
- ✅ Linux

## 📝 代码规范

### Python后端
- 遵循PEP 8规范
- 使用类型提示
- 完整的docstring文档
- 中文注释辅助理解

### JavaScript前端
- 函数式组件和Hooks
- JSDoc注释
- 模块化CSS
- 语义化命名

## 🤝 贡献指南

欢迎贡献代码、报告问题或提出建议！

1. Fork本项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启Pull Request

## 📄 许可证

本项目采用 MIT 许可证

## 🙏 致谢

- [FastAPI](https://fastapi.tiangolo.com/) - 现代化的Python Web框架
- [LangChain](https://www.langchain.com/) - LLM应用开发框架
- [ChromaDB](https://www.trychroma.com/) - 向量数据库
- [React](https://react.dev/) - 用户界面库
- [Vite](https://vitejs.dev/) - 快速的前端构建工具

## 📞 支持

如有问题或建议，请提交Issue或联系维护者。

---

**享受与AI助手的智能对话体验！** 🎉
