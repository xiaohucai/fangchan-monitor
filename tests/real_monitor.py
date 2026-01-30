#!/usr/bin/env python3
"""
真实监控佛山房产交易网站
使用内容处理集成截图并识别数据
"""
import os
import subprocess
import json
from datetime import datetime

def capture_webpage(url, output_path):
    """
    使用 puppeteer 截图网页
    """
    # 创建临时目录
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # 使用 puppeteer 截图
    js_code = f'''
    const puppeteer = require('puppeteer');
    (async () => {{
        const browser = await puppeteer.launch({{
            headless: true,
            args: ['--no-sandbox', '--disable-setuid-sandbox']
        }});
        const page = await browser.newPage();

        // 设置视口大小
        await page.setViewport({{ width: 1920, height: 1080 }});

        // 访问目标网页
        console.log('正在访问网页:', '{url}');
        await page.goto('{url}', {{ waitUntil: 'networkidle2', timeout: 60000 }});

        // 等待页面加载完成
        await page.waitForTimeout(3000);

        // 截图整个页面
        console.log('正在截图...');
        await page.screenshot({{
            path: '{output_path}',
            fullPage: true
        }});

        console.log('截图完成');

        await browser.close();
    }})();
    '''

    # 将 JS 代码写入临时文件
    temp_js = '/tmp/capture.js'
    with open(temp_js, 'w', encoding='utf-8') as f:
        f.write(js_code)

    # 执行 Node.js 脚本
    try:
        result = subprocess.run(
            ['node', temp_js],
            capture_output=True,
            text=True,
            timeout=60
        )
        print(result.stdout)
        if result.stderr:
            print("Error:", result.stderr)
        return result.returncode == 0
    except subprocess.TimeoutExpired:
        print("截图超时")
        return False
    except Exception as e:
        print(f"截图失败: {e}")
        return False

def main():
    """主函数"""
    print("=" * 80)
    print("📊 真实监控佛山房产交易网站")
    print("=" * 80)
    print()

    url = "https://fsfc.fszj.foshan.gov.cn/"
    workspace_path = os.getenv("COZE_WORKSPACE_PATH", "/workspace/projects")
    screenshot_path = os.path.join(workspace_path, "tmp", "fangchan_screenshot.png")

    print(f"🔗 目标网址: {url}")
    print(f"📸 截图路径: {screenshot_path}")
    print()

    # 检查 puppeteer 是否安装
    try:
        subprocess.run(['node', '--version'], check=True, capture_output=True)
        print("✅ Node.js 已安装")
    except:
        print("❌ Node.js 未安装，尝试安装...")
        subprocess.run(['apt-get', 'update'], capture_output=True)
        subprocess.run(['apt-get', 'install', '-y', 'nodejs'], capture_output=True)

    # 检查 puppeteer 是否安装
    try:
        result = subprocess.run(['npm', 'list', 'puppeteer'], capture_output=True, text=True)
        if 'puppeteer' in result.stdout:
            print("✅ Puppeteer 已安装")
        else:
            print("📦 正在安装 Puppeteer...")
            subprocess.run(['npm', 'install', 'puppeteer'], check=True)
    except:
        print("📦 正在安装 Puppeteer...")
        subprocess.run(['npm', 'install', 'puppeteer'], check=True)

    print()
    print("🚀 开始截图...")
    success = capture_webpage(url, screenshot_path)

    if success:
        print(f"✅ 截图成功！文件保存在: {screenshot_path}")
        print()
        print("💡 下一步：使用大模型识别截图中的数据")
    else:
        print("❌ 截图失败")

    print()
    print("=" * 80)

if __name__ == "__main__":
    main()
