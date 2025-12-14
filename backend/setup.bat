@echo off
echo ========================================
echo RAG个人博客后端环境设置脚本
echo ========================================
echo.

REM 检查Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [X] 错误: 未找到Python，请先安装Python 3.9+
    pause
    exit /b 1
)

echo [✓] 检测到Python

REM 创建虚拟环境
if not exist venv (
    echo [i] 创建虚拟环境...
    python -m venv venv
    echo [✓] 虚拟环境创建成功
) else (
    echo [✓] 虚拟环境已存在
)

REM 激活虚拟环境
call venv\Scripts\activate.bat

REM 升级pip
echo [i] 升级pip...
python -m pip install --upgrade pip

REM 安装依赖
echo [i] 安装依赖包...
pip install -r requirements.txt

if errorlevel 1 (
    echo [!] 依赖安装失败，尝试使用国内镜像...
    pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
)

echo.
echo [✓] 环境设置完成！
echo.
echo 下一步:
echo 1. 编辑 .env 文件，填入你的API密钥
echo 2. 将博客文章（.md文件）放入 data/articles/ 目录
echo 3. 运行 start.bat 启动服务
echo 4. 访问 http://localhost:8000/docs 调用 /articles/reindex 初始化数据
echo.

pause
