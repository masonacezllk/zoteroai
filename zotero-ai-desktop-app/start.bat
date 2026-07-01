@echo off
REM Zotero AI Desktop App 启动脚本 (Windows)

echo 🚀 正在启动 Zotero AI Desktop App...

REM 检查 Python 后端依赖
echo 📦 检查 Python 依赖...
cd backend
pip install -q -r requirements.txt
cd ..

REM 启动 Python 后端
echo 🔧 启动 Python 后端服务 (端口 5001)...
start "Zotero AI Backend" python backend/server.py
timeout /t 3 /nobreak > nul

REM 检查后端是否启动成功
curl -s http://localhost:5001/api/health > nul 2>&1
if errorlevel 1 (
    echo ❌ 后端启动失败!
    taskkill /FI "WINDOWTITLE eq Zotero AI Backend*" /T /F > nul 2>&1
    exit /b 1
)

echo ✅ 后端服务已启动

REM 安装 Node.js 依赖 (如果尚未安装)
if not exist "node_modules" (
    echo 📦 安装 Node.js 依赖...
    call npm install --legacy-peer-deps
)

REM 启动 Electron 应用
echo 🖥️  启动 Electron 桌面应用...
call npm start

echo 🛑 应用已关闭
pause
