@echo off
echo ========================================
echo RAG个人博客后端服务启动脚本
echo ========================================
echo.

REM 激活虚拟环境
if exist venv\Scripts\activate.bat (
    call venv\Scripts\activate.bat
    echo [✓] 虚拟环境已激活
) else (
    echo [!] 警告: 未找到虚拟环境，请先运行 setup.bat
    pause
    exit /b 1
)

REM 检查.env文件
if not exist .env (
    echo [!] 警告: 未找到.env文件
    echo [i] 正在复制.env.example到.env...
    copy .env.example .env
    echo [!] 请编辑.env文件并填入你的API密钥
    notepad .env
    pause
)

echo.
echo [i] 启动后端服务...
echo [i] API文档: http://localhost:8000/docs
echo [i] 按 Ctrl+C 停止服务
echo.

REM 启动服务
python -m app.main

pause
