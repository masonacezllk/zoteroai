# Zotero AI Clone - 桌面应用

一个类似 Zotero 的文献管理桌面应用，支持 DeepSeek AI 自动提取元数据和生成总结。

## 功能特点

- 📚 **文献管理**: 类似 Zotero 的界面，支持 PDF 上传和管理
- 🤖 **AI 元数据提取**: 自动从 PDF 中提取标题、作者、年份、期刊、DOI、摘要等信息
- 📝 **AI 智能总结**: 自动生成中文结构化总结（研究问题、方法、发现、局限性）
- ☁️ **WebDAV 同步**: 预留 WebDAV 配置，支持云端同步
- 💻 **跨平台**: 支持 Windows、macOS、Linux

## 项目结构

```
zotero-ai-desktop-app/
├── src/                    # Electron 前端
│   ├── main.js            # Electron 主进程
│   ├── preload.js         # 预加载脚本
│   └── index.html         # 用户界面
├── backend/               # Python 后端
│   ├── server.py          # Flask API 服务器
│   └── requirements.txt   # Python 依赖
├── assets/                # 应用图标等资源
├── start.sh               # 一键启动脚本 (Linux/macOS)
├── start.bat              # 一键启动脚本 (Windows)
└── package.json           # Node.js 配置
```

## 快速开始

### 方法一：使用启动脚本 (推荐)

**Linux/macOS:**
```bash
cd zotero-ai-desktop-app
./start.sh
```

**Windows:**
```cmd
cd zotero-ai-desktop-app
start.bat
```

### 方法二：手动启动

**1. 安装 Node.js 依赖**
```bash
cd zotero-ai-desktop-app
npm install --legacy-peer-deps
```

**2. 安装 Python 依赖**
```bash
cd backend
pip install -r requirements.txt
```

**3. 启动后端服务**
```bash
# 在终端 1 中
python backend/server.py
# 后端将运行在 http://localhost:5001
```

**4. 启动桌面应用**
```bash
# 在终端 2 中
npm start
```

**打包为可执行文件:**

```bash
# Windows
npm run build:win

# macOS
npm run build:mac

# Linux
npm run build:linux
```

## 使用说明

1. **设置 API Key**: 在左侧边栏输入你的 DeepSeek API Key (格式：sk-...)
2. **上传 PDF**: 点击"上传 PDF"按钮选择文献文件
3. **自动处理**: AI 会自动提取元数据并生成总结
4. **查看结果**: 在右侧查看详情，包括元数据和 AI 总结
5. **WebDAV 同步** (可选): 配置 WebDAV 信息进行云端同步

## 技术栈

- **前端**: Electron + HTML/CSS/JavaScript
- **后端**: Python + Flask
- **AI**: DeepSeek Chat API
- **PDF 处理**: PyPDF2

## 注意事项

- 需要有效的 DeepSeek API Key 才能使用 AI 功能
- PDF 文本提取质量取决于 PDF 本身的可读性
- 首次使用请确保网络连接正常

## License

MIT
