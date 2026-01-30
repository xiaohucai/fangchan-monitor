#!/usr/bin/env python3
"""
获取佛山房产交易网站内容并识别数据
"""
import requests
from bs4 import BeautifulSoup
import json
from datetime import datetime

def fetch_webpage_content():
    """获取网页内容"""
    url = "https://fsfc.fszj.foshan.gov.cn/"

    print("=" * 80)
    print("📊 真实监控佛山房产交易网站")
    print("=" * 80)
    print()

    try:
        print(f"🔗 正在访问: {url}")
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }

        response = requests.get(url, headers=headers, timeout=30)
        response.encoding = 'utf-8'

        print(f"✅ 访问成功！状态码: {response.status_code}")
        print(f"📄 页面内容长度: {len(response.text)} 字符")
        print()

        # 解析 HTML
        soup = BeautifulSoup(response.text, 'html.parser')

        # 查找包含房产交易数据的关键词
        html_content = response.text

        # 保存原始 HTML 到文件
        workspace_path = os.getenv("COZE_WORKSPACE_PATH", "/workspace/projects")
        html_file = os.path.join(workspace_path, "tmp", "fangchan_page.html")
        os.makedirs(os.path.dirname(html_file), exist_ok=True)

        with open(html_file, 'w', encoding='utf-8') as f:
            f.write(response.text)

        print(f"💾 页面 HTML 已保存到: {html_file}")
        print()

        # 查找包含关键信息的部分
        keywords = ["房产交易", "商品住房", "新建商品房", "存量房", "成交", "套数", "面积", "禅城区", "南海区", "顺德区", "高明区", "三水区"]

        print("🔍 正在查找关键词...")
        found_keywords = []
        for keyword in keywords:
            if keyword in html_content:
                found_keywords.append(keyword)

        print(f"✅ 找到 {len(found_keywords)} 个关键词: {', '.join(found_keywords)}")
        print()

        # 尝试提取可能的表格数据
        tables = soup.find_all('table')
        print(f"📋 页面包含 {len(tables)} 个表格")

        if tables:
            for idx, table in enumerate(tables[:3]):  # 只显示前3个表格
                print(f"\n表格 {idx + 1}:")
                rows = table.find_all('tr')
                if rows:
                    for row_idx, row in enumerate(rows[:5]):  # 只显示前5行
                        cols = row.find_all(['td', 'th'])
                        if cols:
                            row_text = ' | '.join([col.get_text(strip=True) for col in cols])
                            print(f"  行 {row_idx + 1}: {row_text[:100]}")

        print()
        print("=" * 80)
        print("💡 下一步：使用大模型分析页面内容并提取房产交易数据")
        print("=" * 80)

        return response.text

    except requests.exceptions.RequestException as e:
        print(f"❌ 访问网页失败: {e}")
        return None
    except Exception as e:
        print(f"❌ 处理失败: {e}")
        return None

if __name__ == "__main__":
    import os
    fetch_webpage_content()
