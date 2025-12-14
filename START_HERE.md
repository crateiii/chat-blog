# 🚀 从这里开始 - RAG个人博客系统

欢迎使用RAG个人博客系统！这是一个完整的入门指南。

## 📚 文档导航

根据你的需求选择合适的文档：

| 文档 | 适用场景 | 阅读时间 |
|------|---------|---------|
| **本文档** | 首次使用，快速了解 | 3分钟 |
| [QUICKSTART.md](./QUICKSTART.md) | 快速部署 | 5分钟 |
| [DEPLOYMENT.md](./DEPLOYMENT.md) | 详细部署和配置 | 20分钟 |
| [README.md](./README.md) | 项目介绍和功能 | 5分钟 |
| [PROJECT_STRUCTURE.md](./PROJECT_STRUCTURE.md) | 深入了解架构 | 15分钟 |

## 🎯 这是什么？

这是一个基于RAG（检索增强生成）技术的智能博客系统。不同于传统博客：

- ❌ **不需要**：浏览文章列表，逐篇查找
- ✅ **只需要**：在对话框输入问题，AI自动检索回答

**示例**：
```
你：Python异步编程有哪些最佳实践？
AI：基于你的博客文章，Python异步编程的最佳实践包括：
    1. 避免在协程中使用阻塞调用...
    2. 使用asyncio.gather并发执行...
    
    📚 相关文章：
    - Python异步编程详解 (相关度: 95%)
```

## 🎬 快速演示

### 1. 系统界面

```
┌─────────────────────────────────────────────────────┐
│ 🤖 智能博客助手                    [+ 新对话]      │
├──────────┬──────────────────────────────────────────┤
│          │                                          │
│ 💬对话历史│  👋 你好！                              │
│          │  我是你的智能博客助手...                │
│ [新对话]  │                                          │
│          │  👤 介绍一下Python异步编程              │
│ 会话1     │  🤖 Python的异步编程主要基于...         │
│ 会话2     │      📚 相关文章：Python异步编程详解    │
│          │                                          │
│          │  [输入你的问题...]          [发送]       │
└──────────┴──────────────────────────────────────────┘
```

### 2. 工作流程

```
你的博客文章（Markdown）
    ↓ 向量化（一次性）
向量数据库（持久化存储）
    ↓ 用户提问
相似度检索 → AI生成回答 + 文章推荐
```

## ⚡ 3分钟快速上手

### 前提条件

- ✅ Windows 11（或Windows 10/macOS/Linux）
- ✅ Python 3.9+ ([下载](https://www.python.org/downloads/))
- ✅ Node.js 16+ ([下载](https://nodejs.org/))
- ✅ OpenAI API密钥 ([获取](https://platform.openai.com/api-keys))

### 步骤1：设置后端（90秒）

打开命令提示符（CMD）：

```bash
# 进入后端目录
cd backend

# 一键设置环境（会自动安装依赖）
setup.bat

# 配置API密钥（会自动打开.env文件）
# 填入：OPENAI_API_KEY=你的密钥

# 启动后端
start.bat
```

### 步骤2：初始化数据（30秒）

新开一个CMD窗口：

```bash
# 索引示例文章
curl -X POST http://localhost:8000/api/v1/articles/reindex

# 或访问：http://localhost:8000/docs 
# 找到reindex接口点击执行
```

### 步骤3：启动前端（60秒）

再开一个CMD窗口：

```bash
cd frontend
npm install
npm run dev
```

### 步骤4：开始使用

访问：http://localhost:3000

试试问：
- "介绍一下Python的异步编程"
- "FastAPI有哪些最佳实践？"
- "什么是RAG技术？"

## 🎨 核心特性

### 1. 智能检索

不是简单的关键词搜索，而是**语义理解**：

```
问题："如何提升Python程序性能？"
检索到：
  - Python异步编程详解 ✓
  - FastAPI性能优化 ✓
  - 不会检索无关的"Python安装教程" ✗
```

### 2. 上下文对话

支持多轮对话，理解上下文：

```
你：什么是异步编程？
AI：异步编程是...

你：它有什么优势？（理解"它"指异步编程）
AI：异步编程的优势包括...
```

### 3. 文章推荐

每次回答都会推荐相关文章：

```
📚 相关文章
┌────────────────────────────────┐
│ Python异步编程详解             │
│ 相关度: 95%                    │
│ 本文介绍Python异步编程...      │
│ [查看全文 →]                   │
└────────────────────────────────┘
```

### 4. 持久化存储

一次向量化，永久使用：

```
第一次：文章 → 向量化 → 存储 ✓
重启后：直接使用 ✓（无需重新向量化）
```

## 📝 添加自己的文章

### 方法1：直接放入目录

```bash
# 1. 将Markdown文件放入
backend/data/articles/my-article.md

# 2. 重新索引
curl -X POST http://localhost:8000/api/v1/articles/reindex
```

### 方法2：API上传

访问 http://localhost:8000/docs

找到 `POST /articles/upload` 上传文件

### 文章格式建议

```markdown
# 文章标题

## 章节1

内容...

## 章节2

内容...
```

**注意**：
- 使用Markdown格式（.md文件）
- 第一行为一级标题
- 结构清晰，便于检索
- 文件名用英文（如：python-tips.md）

## 🔧 常见问题

### Q1: API密钥错误

**错误**：401 Unauthorized

**解决**：
1. 检查 `backend/.env` 文件
2. 确认 `OPENAI_API_KEY=sk-...` 正确
3. 验证密钥是否有效和有余额

### Q2: 后端启动失败

**错误**：ModuleNotFoundError

**解决**：
```bash
cd backend
venv\Scripts\activate
pip install -r requirements.txt
```

### Q3: 前端无法连接

**解决**：
1. 确认后端在运行（http://localhost:8000）
2. 清除浏览器缓存
3. 检查控制台错误信息

### Q4: 检索不到文章

**解决**：
```bash
# 重新索引
curl -X POST http://localhost:8000/api/v1/articles/reindex

# 检查状态
curl http://localhost:8000/health
```

### Q5: 端口被占用

**解决**：
```bash
# 查找占用进程
netstat -ano | findstr :8000
netstat -ano | findstr :3000

# 结束进程
taskkill /F /PID <进程ID>
```

## 💡 使用技巧

### 1. 提问技巧

**好的问题**：
- ✅ "Python异步编程有哪些最佳实践？"
- ✅ "如何优化FastAPI性能？"
- ✅ "RAG技术的优势是什么？"

**不太好的问题**：
- ❌ "Python"（太宽泛）
- ❌ "告诉我所有东西"（不具体）

### 2. 优化检索效果

编辑 `backend/app/config.py`：

```python
# 返回更多结果
top_k: int = 10  # 默认5

# 更小的分块（更精确）
chunk_size: int = 500  # 默认1000

# 更大的重叠（更好的上下文）
chunk_overlap: int = 100  # 默认200
```

### 3. 切换模型

在 `backend/.env` 中：

```env
# 使用GPT-4（更好但更贵）
OPENAI_MODEL=gpt-4

# 使用国内服务
OPENAI_BASE_URL=https://api.your-service.com/v1
```

### 4. 查看日志

```bash
# 后端日志
type backend\app.log

# 实时监控
tail -f backend\app.log
```

## 📊 系统要求

### 最低配置
- CPU: 双核
- 内存: 4GB
- 存储: 1GB

### 推荐配置
- CPU: 四核
- 内存: 8GB
- 存储: 2GB
- 网络: 稳定的网络连接

## 🎓 学习路径

### 初级（已完成）
- ✅ 部署运行系统
- ✅ 添加文章
- ✅ 基本使用

### 中级（可选）
- 📖 阅读 [DEPLOYMENT.md](./DEPLOYMENT.md) 了解详细配置
- 📖 阅读 [PROJECT_STRUCTURE.md](./PROJECT_STRUCTURE.md) 了解架构
- 🔧 调整RAG参数优化效果
- 🎨 自定义前端样式

### 高级（扩展）
- 💻 添加用户认证
- 💾 集成数据库
- 🚀 部署到云服务器
- 🔌 集成其他功能

## 🆘 获取帮助

1. **查看文档**
   - 详细部署：[DEPLOYMENT.md](./DEPLOYMENT.md)
   - 快速开始：[QUICKSTART.md](./QUICKSTART.md)
   - 项目结构：[PROJECT_STRUCTURE.md](./PROJECT_STRUCTURE.md)

2. **检查日志**
   - 后端：`backend/app.log`
   - 前端：浏览器控制台（F12）

3. **API文档**
   - http://localhost:8000/docs

4. **健康检查**
   - http://localhost:8000/health

## 🎉 下一步

现在你已经了解了基础知识，可以：

1. ✨ **开始使用**：访问 http://localhost:3000
2. 📝 **添加文章**：将你的Markdown文章放入 `backend/data/articles/`
3. 🎨 **自定义**：修改样式、调整参数
4. 📚 **深入学习**：阅读详细文档了解更多

## 📞 反馈

有问题或建议？
- 查看文档
- 检查日志
- 提交Issue

---

**祝你使用愉快！** 🎊

开始探索：http://localhost:3000
