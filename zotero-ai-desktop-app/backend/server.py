#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Zotero AI Clone - Backend Server
处理 PDF 解析和 DeepSeek AI 调用
"""

import os
import sys
import json
import base64
import re
from flask import Flask, request, jsonify
from flask_cors import CORS
import PyPDF2
import requests

app = Flask(__name__)
CORS(app)

# DeepSeek API endpoint
DEEPSEEK_API_URL = "https://api.deepseek.com/v1/chat/completions"

def extract_text_from_pdf_base64(pdf_base64):
    """从 base64 编码的 PDF 中提取文本"""
    try:
        pdf_bytes = base64.b64decode(pdf_base64)
        pdf_reader = PyPDF2.PdfReader(pdf_bytes)
        text = ""
        for page in pdf_reader.pages[:10]:  # 只读取前 10 页
            text += page.extract_text() or ""
        return text
    except Exception as e:
        print(f"PDF 提取错误：{e}")
        return ""

def extract_metadata_with_ai(text, api_key):
    """使用 DeepSeek AI 提取文献元数据"""
    
    metadata_prompt = f"""请从以下学术论文文本中提取元数据信息，并以严格的 JSON 格式返回（不要包含任何其他文字）：

需要提取的字段：
- title: 论文标题（中文或英文）
- authors: 作者列表，用分号分隔
- year: 发表年份（4 位数字）
- journal: 期刊/会议名称
- doi: DOI 号（如果有）
- abstract: 摘要内容
- keywords: 关键词，用分号分隔

论文文本：
{text[:8000]}

请只返回 JSON，格式如下：
{{
    "title": "论文标题",
    "authors": "作者 1; 作者 2; 作者 3",
    "year": "2024",
    "journal": "期刊名称",
    "doi": "10.xxxx/xxxxx",
    "abstract": "摘要内容...",
    "keywords": "关键词 1; 关键词 2; 关键词 3"
}}
"""

    try:
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}"
        }
        
        payload = {
            "model": "deepseek-chat",
            "messages": [
                {"role": "system", "content": "你是一个学术文献分析助手，专门提取论文元数据。请只返回 JSON 格式的结果。"},
                {"role": "user", "content": metadata_prompt}
            ],
            "temperature": 0.1,
            "max_tokens": 1000
        }
        
        response = requests.post(DEEPSEEK_API_URL, headers=headers, json=payload, timeout=60)
        response.raise_for_status()
        
        result = response.json()
        content = result['choices'][0]['message']['content']
        
        # 尝试提取 JSON
        json_match = re.search(r'\{.*\}', content, re.DOTALL)
        if json_match:
            metadata = json.loads(json_match.group())
            return metadata
        else:
            return {}
            
    except Exception as e:
        print(f"AI 元数据提取错误：{e}")
        return {}

def generate_summary_with_ai(text, api_key):
    """使用 DeepSeek AI 生成论文总结"""
    
    summary_prompt = f"""请阅读以下学术论文内容，并用中文生成一个结构化的总结，包括：

1. 研究问题：这篇论文要解决什么问题？
2. 研究方法：使用了什么方法或技术？
3. 主要发现：得出了什么重要结论或发现？
4. 局限性：研究有什么局限性或未来方向？

请用简洁清晰的中文回答，每个部分用标题标注。

论文内容：
{text[:8000]}
"""

    try:
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}"
        }
        
        payload = {
            "model": "deepseek-chat",
            "messages": [
                {"role": "system", "content": "你是一个学术文献总结助手，擅长用简洁清晰的中文总结论文要点。"},
                {"role": "user", "content": summary_prompt}
            ],
            "temperature": 0.3,
            "max_tokens": 1500
        }
        
        response = requests.post(DEEPSEEK_API_URL, headers=headers, json=payload, timeout=90)
        response.raise_for_status()
        
        result = response.json()
        summary = result['choices'][0]['message']['content']
        
        return summary
        
    except Exception as e:
        print(f"AI 总结生成错误：{e}")
        return "生成总结时出错：" + str(e)

@app.route('/api/analyze', methods=['POST'])
def analyze_pdf():
    """分析上传的 PDF 文件"""
    
    data = request.get_json()
    
    if not data or 'pdf_base64' not in data:
        return jsonify({'error': '缺少 PDF 数据'}), 400
    
    if 'api_key' not in data:
        return jsonify({'error': '缺少 API Key'}), 400
    
    pdf_base64 = data['pdf_base64']
    api_key = data['api_key']
    
    # 提取 PDF 文本
    print("正在提取 PDF 文本...")
    text = extract_text_from_pdf_base64(pdf_base64)
    
    if not text.strip():
        return jsonify({'error': '无法从 PDF 中提取文本'}), 400
    
    # 使用 AI 提取元数据
    print("正在使用 AI 提取元数据...")
    metadata = extract_metadata_with_ai(text, api_key)
    
    # 使用 AI 生成总结
    print("正在生成 AI 总结...")
    summary = generate_summary_with_ai(text, api_key)
    
    return jsonify({
        'metadata': metadata,
        'summary': summary
    })

@app.route('/api/health', methods=['GET'])
def health_check():
    """健康检查"""
    return jsonify({'status': 'ok'})

if __name__ == '__main__':
    port = 5001
    print(f"🚀 Zotero AI Backend 启动在 http://localhost:{port}")
    app.run(host='0.0.0.0', port=port, debug=False)
