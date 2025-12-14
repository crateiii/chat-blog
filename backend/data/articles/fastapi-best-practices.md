# FastAPI最佳实践指南

## 简介

FastAPI是一个现代、快速（高性能）的Web框架，用于构建APIs。它基于Python 3.6+的类型提示，具有自动生成文档、数据验证等强大功能。

## 项目结构

### 推荐的项目结构

```
project/
├── app/
│   ├── __init__.py
│   ├── main.py           # 应用入口
│   ├── config.py         # 配置管理
│   ├── models/           # 数据模型
│   │   ├── __init__.py
│   │   └── schemas.py
│   ├── api/              # API路由
│   │   ├── __init__.py
│   │   └── endpoints.py
│   ├── services/         # 业务逻辑
│   └── utils/            # 工具函数
├── tests/                # 测试
├── requirements.txt
└── .env
```

## 配置管理

使用Pydantic的BaseSettings进行配置管理：

```python
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "My API"
    debug: bool = False
    database_url: str
    
    class Config:
        env_file = ".env"

settings = Settings()
```

## 依赖注入

FastAPI的依赖注入系统非常强大：

```python
from fastapi import Depends

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/users/")
async def read_users(db: Session = Depends(get_db)):
    users = db.query(User).all()
    return users
```

## 数据验证

使用Pydantic模型进行数据验证：

```python
from pydantic import BaseModel, Field, validator

class UserCreate(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    email: str
    password: str = Field(..., min_length=8)
    
    @validator('email')
    def email_must_be_valid(cls, v):
        if '@' not in v:
            raise ValueError('无效的邮箱地址')
        return v
```

## 错误处理

### 自定义异常处理器

```python
from fastapi import HTTPException, Request
from fastapi.responses import JSONResponse

class CustomException(Exception):
    def __init__(self, message: str):
        self.message = message

@app.exception_handler(CustomException)
async def custom_exception_handler(request: Request, exc: CustomException):
    return JSONResponse(
        status_code=400,
        content={"message": exc.message}
    )
```

## 异步编程

充分利用FastAPI的异步特性：

```python
@app.get("/async-endpoint")
async def async_endpoint():
    # 异步数据库查询
    result = await db.fetch_one("SELECT * FROM users")
    
    # 异步HTTP请求
    async with aiohttp.ClientSession() as session:
        async with session.get('http://example.com') as response:
            data = await response.json()
    
    return {"result": result, "data": data}
```

## 中间件

### CORS中间件

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### 自定义中间件

```python
from fastapi import Request
import time

@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    response.headers["X-Process-Time"] = str(process_time)
    return response
```

## 后台任务

使用BackgroundTasks处理后台任务：

```python
from fastapi import BackgroundTasks

def send_email(email: str, message: str):
    # 发送邮件逻辑
    pass

@app.post("/send-notification/")
async def send_notification(
    email: str,
    background_tasks: BackgroundTasks
):
    background_tasks.add_task(send_email, email, "通知消息")
    return {"message": "通知已发送"}
```

## 认证和授权

### JWT认证

```python
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

async def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise HTTPException(status_code=401)
        return username
    except JWTError:
        raise HTTPException(status_code=401)

@app.get("/users/me")
async def read_users_me(current_user: str = Depends(get_current_user)):
    return {"username": current_user}
```

## 数据库集成

### SQLAlchemy异步集成

```python
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker

engine = create_async_engine(DATABASE_URL)
async_session = sessionmaker(
    engine, class_=AsyncSession, expire_on_commit=False
)

async def get_db() -> AsyncSession:
    async with async_session() as session:
        yield session
```

## 性能优化

### 1. 使用异步操作

尽可能使用异步数据库驱动和HTTP客户端。

### 2. 响应模型优化

```python
from typing import List

class UserResponse(BaseModel):
    id: int
    username: str
    # 只返回必要的字段
    
    class Config:
        orm_mode = True

@app.get("/users/", response_model=List[UserResponse])
async def get_users():
    users = await get_all_users()
    return users
```

### 3. 数据库连接池

配置合适的连接池大小：

```python
engine = create_async_engine(
    DATABASE_URL,
    pool_size=20,
    max_overflow=0
)
```

## 测试

### 使用TestClient进行测试

```python
from fastapi.testclient import TestClient

client = TestClient(app)

def test_read_main():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello World"}
```

## 日志

### 配置日志

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

@app.get("/endpoint")
async def endpoint():
    logger.info("处理请求")
    return {"status": "ok"}
```

## 文档

FastAPI自动生成交互式API文档：

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### 自定义文档

```python
app = FastAPI(
    title="My API",
    description="API文档描述",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)
```

## 部署建议

### 1. 使用Uvicorn

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

### 2. Docker部署

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### 3. 使用Gunicorn + Uvicorn Workers

```bash
gunicorn app.main:app \
    --workers 4 \
    --worker-class uvicorn.workers.UvicornWorker \
    --bind 0.0.0.0:8000
```

## 安全最佳实践

1. **输入验证**: 使用Pydantic模型验证所有输入
2. **SQL注入防护**: 使用ORM或参数化查询
3. **HTTPS**: 在生产环境使用HTTPS
4. **速率限制**: 实现API速率限制
5. **敏感信息**: 不要在响应中暴露敏感信息

## 总结

FastAPI是一个功能强大、易于使用的Web框架。遵循最佳实践可以帮助你构建高性能、可维护的API应用。

关键要点：
- 合理的项目结构
- 使用依赖注入
- 充分利用类型提示和数据验证
- 异步编程提升性能
- 完善的错误处理
- 安全性考虑

持续学习和实践这些最佳实践，将帮助你更好地使用FastAPI。
