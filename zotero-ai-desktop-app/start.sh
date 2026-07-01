#!/bin/bash
# Zotero AI Desktop App 启动脚本

echo "🚀 正在启动 Zotero AI Desktop App..."

# 检查 Python 后端依赖
echo "📦 检查 Python 依赖..."
cd backend
pip install -q -r requirements.txt
cd ..

# 启动 Python 后端
echo "🔧 启动 Python 后端服务 (端口 5001)..."
python backend/server.py &
BACKEND_PID=$!
sleep 2

# 检查后端是否启动成功
if ! curl -s http://localhost:5001/api/health > /dev/null; then
    echo "❌ 后端启动失败!"
    kill $BACKEND_PID 2>/dev/null
    exit 1
fi

echo "✅ 后端服务已启动 (PID: $BACKEND_PID)"

# 安装 Node.js 依赖 (如果尚未安装)
if [ ! -d "node_modules" ]; then
    echo "📦 安装 Node.js 依赖..."
    npm install --legacy-peer-deps
fi

# 启动 Electron 应用
echo "🖥️  启动 Electron 桌面应用..."
npm start

# 清理
echo "🛑 关闭应用，清理中..."
kill $BACKEND_PID 2>/dev/null
