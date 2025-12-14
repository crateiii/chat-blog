# 📦 RAG个人博客系统部署文档

本文档详细说明如何在Windows 11系统上部署和运行RAG个人博客系统。

## 📋 目录

- [系统要求](#系统要求)
- [环境准备](#环境准备)
- [后端部署](#后端部署)
- [前端部署](#前端部署)
- [数据初始化](#数据初始化)
- [常见问题](#常见问题)
- [维护和更新](#维护和更新)

## 系统要求

### 硬件要求
- **CPU**: 建议4核心以上
- **内存**: 建议8GB以上
- **存储**: 至少2GB可用空间

### 软件要求
- **操作系统**: Windows 11（也支持Windows 10、macOS、Linux）
- **Python**: 3.9或更高版本
- **Node.js**: 16.0或更高版本
- **npm**: 8.0或更高版本

### 网络要求
- 需要访问OpenAI API（或配置的其他API服务）
- 如在国内，可能需要配置代理或使用国内API服务

## 环境准备

### 1. 安装Python

#### 下载Python
1. 访问 [Python官网](https://www.python.org/downloads/)
2. 下载Python 3.9+（推荐3.11）
3. 运行安装程序

#### 安装配置
- ✅ 勾选 "Add Python to PATH"
- ✅ 勾选 "Install pip"
- 点击 "Install Now"

#### 验证安装
```bash
python --version
pip --version
```

### 2. 安装Node.js

#### 下载Node.js
1. 访问 [Node.js官网](https://nodejs.org/)
2. 下载LTS版本（推荐18.x）
3. 运行安装程序，使用默认设置

#### 验证安装
```bash
node --version
npm --version
```

### 3. 获取API密钥

本系统需要OpenAI API密钥（或兼容的服务）：

#### 使用OpenAI官方API
1. 访问 [OpenAI平台](https://platform.openai.com/)
2. 注册并登录账号
3. 进入 API Keys 页面
4. 创建新的API密钥
5. 保存密钥（只显示一次）

#### 使用国内API服务（可选）
也可使用兼容OpenAI接口的国内服务：
- 阿里云百炼
- 智谱AI
- DeepSeek
- 月之暗面（Moonshot）

需要配置对应的base_url和api_key。

## 后端部署

### 1. 准备工作

```bash
# 克隆或下载项目
cd /path/to/rag-blog

# 进入后端目录
cd backend
```

### 2. 创建虚拟环境

```bash
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境（Windows）
venv\Scripts\activate

# 激活虚拟环境（macOS/Linux）
# source venv/bin/activate
```

激活后，命令提示符前会显示 `(venv)`。

### 3. 安装依赖

```bash
# 升级pip（可选）
python -m pip install --upgrade pip

# 安装项目依赖
pip install -r requirements.txt
```

如遇到安装问题，可以尝试：
```bash
# 使用国内镜像源
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 4. 配置环境变量

```bash
# 复制环境变量示例文件
copy .env.example .env

# 编辑.env文件
notepad .env
```

在 `.env` 文件中配置：

```env
# OpenAI API配置
OPENAI_API_KEY=sk-your-api-key-here

# 如使用代理或国内服务，配置base_url
# OPENAI_BASE_URL=https://api.openai.com/v1

# 可选：模型配置
# OPENAI_MODEL=gpt-3.5-turbo
# EMBEDDING_MODEL=text-embedding-ada-002
```

**重要提示**：
- 不要将 `.env` 文件提交到版本控制
- 确保 API 密钥安全，不要泄露
- 如使用国内服务，修改 `OPENAI_BASE_URL` 为对应的API地址

### 5. 准备文章数据

将你的博客文章（Markdown格式）放入 `data/articles/` 目录：

```bash
# 文章格式示例
# data/articles/my-article.md

# 文章标题

文章内容...
```

**文章编写规范**：
- 使用Markdown格式（.md文件）
- 第一行建议为一级标题（# 标题）
- 内容结构清晰，便于检索
- 文件名使用英文，建议用连字符分隔

### 6. 启动后端服务

```bash
# 确保在backend目录且虚拟环境已激活
python -m app.main
```

成功启动后会显示：
```
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### 7. 验证后端

打开浏览器访问：

- **API文档**: http://localhost:8000/docs
- **健康检查**: http://localhost:8000/health
- **API根路径**: http://localhost:8000/

## 前端部署

### 1. 进入前端目录

打开新的命令提示符窗口：

```bash
cd /path/to/rag-blog/frontend
```

### 2. 安装依赖

```bash
npm install
```

如遇到网络问题，可使用国内镜像：
```bash
# 使用淘宝镜像
npm install --registry=https://registry.npmmirror.com
```

### 3. 启动开发服务器

```bash
npm run dev
```

成功启动后会显示：
```
  VITE v5.0.8  ready in 500 ms

  ➜  Local:   http://localhost:3000/
  ➜  Network: use --host to expose
```

### 4. 访问应用

打开浏览器访问：http://localhost:3000

## 数据初始化

### 1. 索引博客文章

首次运行需要将文章索引到向量数据库：

#### 方法一：通过API文档
1. 访问 http://localhost:8000/docs
2. 找到 `/api/v1/articles/reindex` 接口
3. 点击 "Try it out"
4. 点击 "Execute"

#### 方法二：使用curl
```bash
curl -X POST http://localhost:8000/api/v1/articles/reindex
```

#### 方法三：使用Python脚本

创建 `init_data.py`：
```python
import requests

response = requests.post('http://localhost:8000/api/v1/articles/reindex')
print(response.json())
```

运行：
```bash
python init_data.py
```

### 2. 验证索引

访问健康检查接口，查看文章数量：
```bash
curl http://localhost:8000/health
```

返回示例：
```json
{
  "status": "healthy",
  "version": "1.0.0",
  "article_count": 5
}
```

### 3. 测试对话

1. 打开前端应用 http://localhost:3000
2. 在输入框输入问题，例如："Python异步编程有哪些最佳实践？"
3. 查看AI回答和推荐的相关文章

## 生产环境部署

### 后端生产部署

#### 1. 使用Gunicorn + Uvicorn

```bash
# 安装Gunicorn
pip install gunicorn

# 启动服务（4个worker进程）
gunicorn app.main:app \
    --workers 4 \
    --worker-class uvicorn.workers.UvicornWorker \
    --bind 0.0.0.0:8000 \
    --access-logfile access.log \
    --error-logfile error.log
```

#### 2. 使用Windows服务（可选）

使用NSSM将应用注册为Windows服务：

1. 下载 [NSSM](https://nssm.cc/download)
2. 安装服务：
```bash
nssm install RAGBlogBackend "C:\path\to\venv\Scripts\python.exe" "C:\path\to\backend\app\main.py"
```

### 前端生产部署

#### 1. 构建前端

```bash
cd frontend
npm run build
```

构建产物在 `dist/` 目录。

#### 2. 部署静态文件

##### 使用Nginx（推荐）
```nginx
server {
    listen 80;
    server_name your-domain.com;

    root /path/to/frontend/dist;
    index index.html;

    location / {
        try_files $uri $uri/ /index.html;
    }

    location /api {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

##### 使用简单HTTP服务器
```bash
cd dist
python -m http.server 3000
```

## 常见问题

### 1. Python依赖安装失败

**问题**: pip install 报错

**解决方案**:
```bash
# 使用国内镜像
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple

# 单独安装失败的包
pip install package-name --no-cache-dir
```

### 2. API密钥无效

**问题**: OpenAI API返回401错误

**解决方案**:
- 检查 `.env` 文件中的 `OPENAI_API_KEY` 是否正确
- 确认API密钥未过期且有足够余额
- 检查是否需要配置代理访问OpenAI

### 3. 向量数据库初始化失败

**问题**: ChromaDB相关错误

**解决方案**:
```bash
# 删除向量数据库目录重新初始化
rmdir /s backend\data\vectordb

# 重新索引
curl -X POST http://localhost:8000/api/v1/articles/reindex
```

### 4. 前端无法连接后端

**问题**: 前端请求失败

**解决方案**:
- 确认后端服务正在运行（http://localhost:8000）
- 检查Vite代理配置（vite.config.js）
- 查看浏览器控制台的错误信息

### 5. 端口被占用

**问题**: 启动时提示端口已被使用

**解决方案**:
```bash
# Windows - 查找占用端口的进程
netstat -ano | findstr :8000
netstat -ano | findstr :3000

# 结束进程（PID为进程ID）
taskkill /F /PID <PID>

# 或者更改端口号
# 后端：修改 app/main.py 中的port参数
# 前端：修改 vite.config.js 中的port配置
```

### 6. 中文编码问题

**问题**: 中文显示乱码

**解决方案**:
- 确保所有文件使用UTF-8编码
- Windows命令提示符设置：
```bash
chcp 65001
```

### 7. 性能问题

**问题**: 响应速度慢

**解决方案**:
- 减少 `top_k` 参数（config.py）
- 使用更快的embedding模型
- 增加后端worker数量
- 考虑使用本地LLM（如llama.cpp）

## 维护和更新

### 添加新文章

1. 将Markdown文件放入 `backend/data/articles/`
2. 调用重新索引API或使用增量添加：
```bash
# 重新索引全部
curl -X POST http://localhost:8000/api/v1/articles/reindex

# 或通过上传接口添加单篇
curl -X POST -F "file=@article.md" http://localhost:8000/api/v1/articles/upload
```

### 备份数据

定期备份重要数据：

```bash
# 备份文章
xcopy backend\data\articles backup\articles /E /I

# 备份向量数据库
xcopy backend\data\vectordb backup\vectordb /E /I

# 备份环境配置
copy backend\.env backup\.env
```

### 更新依赖

```bash
# 更新Python依赖
pip install --upgrade -r requirements.txt

# 更新Node.js依赖
npm update
```

### 监控和日志

- **后端日志**: `backend/app.log`
- **访问日志**: 查看Uvicorn/Gunicorn输出
- **前端日志**: 浏览器开发者工具控制台

### 性能监控

访问以下接口获取系统状态：
```bash
# 健康检查
curl http://localhost:8000/health

# 会话统计
curl http://localhost:8000/api/v1/chat/sessions
```

## 安全建议

1. **API密钥安全**
   - 不要将 `.env` 文件提交到版本控制
   - 定期轮换API密钥
   - 使用环境变量而非硬编码

2. **网络安全**
   - 生产环境使用HTTPS
   - 配置防火墙规则
   - 实施速率限制

3. **数据安全**
   - 定期备份数据
   - 限制文件上传大小
   - 验证用户输入

4. **访问控制**
   - 考虑添加用户认证
   - 实施RBAC（基于角色的访问控制）
   - 记录审计日志

## 技术支持

如遇到问题：

1. 查看本文档的常见问题部分
2. 查看后端日志 `backend/app.log`
3. 访问API文档 http://localhost:8000/docs
4. 提交Issue到项目仓库

## 下一步

部署完成后，你可以：

1. ✅ 添加更多博客文章
2. ✅ 自定义UI样式
3. ✅ 调整RAG参数优化效果
4. ✅ 集成更多功能（如用户认证、评论等）
5. ✅ 部署到云服务器

---

**祝你使用愉快！** 🎉

如有问题欢迎反馈。
