#!/usr/bin/env python3
"""
使用 Selenium 截图佛山房产交易网站
"""
import os
import time
from datetime import datetime

def capture_with_selenium():
    """使用 Selenium 截图"""
    url = "https://fsfc.fszj.foshan.gov.cn/"
    workspace_path = os.getenv("COZE_WORKSPACE_PATH", "/workspace/projects")
    screenshot_path = os.path.join(workspace_path, "tmp", "fangchan_screenshot.png")

    os.makedirs(os.path.dirname(screenshot_path), exist_ok=True)

    try:
        from selenium import webdriver
        from selenium.webdriver.chrome.options import Options
        from selenium.webdriver.chrome.service import Service

        print("🚀 正在启动浏览器...")

        # 配置 Chrome 选项
        chrome_options = Options()
        chrome_options.add_argument('--headless')  # 无头模式
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--disable-gpu')
        chrome_options.add_argument('--window-size=1920,1080')

        # 创建浏览器驱动
        driver = webdriver.Chrome(options=chrome_options)

        print(f"🔗 正在访问: {url}")
        driver.get(url)

        # 等待页面加载
        print("⏳ 等待页面加载...")
        time.sleep(5)

        # 截图
        print("📸 正在截图...")
        driver.save_screenshot(screenshot_path)

        print(f"✅ 截图成功！保存到: {screenshot_path}")

        # 获取页面标题
        print(f"📝 页面标题: {driver.title}")

        # 关闭浏览器
        driver.quit()

        return True, screenshot_path

    except ImportError:
        print("❌ Selenium 未安装，正在安装...")
        import subprocess
        subprocess.run(['pip', 'install', 'selenium'], check=True)
        print("✅ Selenium 安装完成，请重新运行")
        return False, None
    except Exception as e:
        print(f"❌ 截图失败: {e}")
        return False, None

if __name__ == "__main__":
    print("=" * 80)
    print("📊 真实监控佛山房产交易网站")
    print("=" * 80)
    print()

    success, path = capture_with_selenium()

    if success:
        print(f"\n💡 截图已保存到: {path}")
        print("🔍 下一步：使用大模型识别截图中的数据")
    else:
        print("\n❌ 截图失败，请检查错误信息")

    print()
    print("=" * 80)
