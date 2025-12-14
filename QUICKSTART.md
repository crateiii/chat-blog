# 🚀 快速开始指南

5分钟快速部署RAG个人博客系统（Windows 11）

## 📝 前置准备

在开始之前，请确保已安装：

- ✅ Python 3.9+ ([下载](https://www.python.org/downloads/))
- ✅ Node.js 16+ ([下载](https://nodejs.org/))
- ✅ OpenAI API密钥 ([获取](https://platform.openai.com/api-keys))

## 🎯 三步部署

### 第一步：设置后端（2分钟）

```bash
# 1. 进入后端目录
cd backend

# 2. 运行设置脚本（自动创建虚拟环境和安装依赖）
setup.bat

# 3. 配置API密钥
# 脚本会自动打开.env文件，填入你的API密钥：
OPENAI_API_KEY=你的API密钥

# 4. 启动后端
start.bat
```

后端启动成功后，会显示：
```
Uvicorn running on http://0.0.0.0:8000
```

保持这个窗口运行，**不要关闭**。

### 第二步：初始化数据（1分钟）

**新开一个命令提示符窗口**，运行：

```bash
# 方法1：使用curl（推荐）
curl -X POST http://localhost:8000/api/v1/articles/reindex

# 方法2：访问API文档
# 打开浏览器访问 http://localhost:8000/docs
# 找到 POST /api/v1/articles/reindex
# 点击 "Try it out" -> "Execute"
```

成功后会显示：
```json
{
  "message": "重新索引完成",
  "total": 2,
  "success": 2
}
```

### 第三步：启动前端（1分钟）

**再开一个新的命令提示符窗口**：

```bash
# 1. 进入前端目录
cd frontend

# 2. 安装依赖
npm install

# 3. 启动前端
npm run dev
```

前端启动成功后，会显示：
```
Local:   http://localhost:3000/
```

## 🎉 开始使用

1. 打开浏览器访问：http://localhost:3000
2. 在输入框中输入问题，例如：
   - "介绍一下Python的异步编程"
   - "FastAPI有哪些最佳实践？"
3. 查看AI回答和推荐的相关文章
4. 点击文章链接查看原文

## 📂 添加自己的博客文章

1. 将Markdown文件（.md）放入 `backend/data/articles/` 目录
2. 重新索引：
```bash
curl -X POST http://localhost:8000/api/v1/articles/reindex
```
3. 刷新前端页面，即可开始提问

## 🛠️ 常用命令

### 后端
```bash
# 启动后端
cd backend
start.bat

# 或手动启动
venv\Scripts\activate
python -m app.main
```

### 前端
```bash
# 启动前端
cd frontend
npm run dev

# 构建生产版本
npm run build
```

### 数据管理
```bash
# 重新索引所有文章
curl -X POST http://localhost:8000/api/v1/articles/reindex

# 查看系统状态
curl http://localhost:8000/health

# 查看API文档
# 访问 http://localhost:8000/docs
```

## ❓ 遇到问题？

### 1. 后端启动失败

**错误**: `ModuleNotFoundError: No module named 'xxx'`

**解决**: 重新安装依赖
```bash
cd backend
venv\Scripts\activate
pip install -r requirements.txt
```

### 2. API密钥错误

**错误**: `401 Unauthorized`

**解决**: 检查 `backend/.env` 文件中的 `OPENAI_API_KEY` 是否正确

### 3. 前端无法连接后端

**解决**: 
- 确认后端正在运行（http://localhost:8000）
- 检查防火墙设置
- 查看浏览器控制台错误信息

### 4. 端口被占用

**错误**: `Address already in use`

**解决**: 结束占用端口的进程
```bash
# 查找占用8000端口的进程
netstat -ano | findstr :8000

# 结束进程（将PID替换为实际的进程ID）
taskkill /F /PID <PID>
```

## 📚 下一步

- 📖 阅读完整文档：[DEPLOYMENT.md](./DEPLOYMENT.md)
- 🔧 自定义配置：编辑 `backend/app/config.py`
- 🎨 修改样式：编辑 `frontend/src/styles/` 目录
- 📝 添加更多文章：放入 `backend/data/articles/`

## 💡 小贴士

1. **保持后端运行**: 前端需要后端API支持
2. **定期备份**: 备份 `backend/data/` 目录
3. **查看日志**: 出现问题时查看 `backend/app.log`
4. **API文档**: http://localhost:8000/docs 有完整的API说明
5. **测试问题**: 尝试不同类型的问题测试系统效果

## 🎯 性能优化建议

1. **调整检索数量**: 编辑 `backend/app/config.py` 中的 `top_k` 参数
2. **选择合适模型**: 使用 `gpt-3.5-turbo` 成本更低，`gpt-4` 效果更好
3. **文章分块大小**: 调整 `chunk_size` 参数（默认1000）

---

**享受你的智能博客系统！** 🎊

有问题？查看 [DEPLOYMENT.md](./DEPLOYMENT.md) 或提交Issue。
