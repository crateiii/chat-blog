@echo off
echo ========================================
echo RAG个人博客前端服务启动脚本
echo ========================================
echo.

REM 检查Node.js
node --version >nul 2>&1
if errorlevel 1 (
    echo [X] 错误: 未找到Node.js，请先安装Node.js 16+
    pause
    exit /b 1
)

REM 检查依赖
if not exist node_modules (
    echo [!] 警告: 未找到node_modules目录
    echo [i] 正在安装依赖...
    call npm install
)

echo [i] 启动前端服务...
echo [i] 应用地址: http://localhost:3000
echo [i] 按 Ctrl+C 停止服务
echo.

REM 启动服务
npm run dev

pause
