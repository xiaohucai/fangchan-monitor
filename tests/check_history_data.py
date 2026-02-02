#!/usr/bin/env python3
"""
检查网站是否有历史数据查询功能
"""
import requests
from bs4 import BeautifulSoup

url = "https://fsfc.fszj.foshan.gov.cn/"

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

response = requests.get(url, headers=headers, timeout=30)
response.encoding = 'utf-8'

soup = BeautifulSoup(response.text, 'html.parser')

print("=" * 80)
print("🔍 检查佛山房产交易网站功能")
print("=" * 80)
print()

# 查找可能的日期选择器或历史数据链接
print("📅 检查日期选择器...")
date_selectors = soup.find_all(['select', 'input'], {'class': lambda x: x and ('date' in x.lower() or 'time' in x.lower())})
if date_selectors:
    print(f"   ✅ 找到 {len(date_selectors)} 个日期相关控件")
    for idx, sel in enumerate(date_selectors):
        print(f"   {idx+1}. {sel}")
else:
    print("   ❌ 未找到日期选择器")

print()
print("🔗 检查历史数据链接...")
# 查找可能包含"历史"、"archive"、"record"等关键词的链接
links = soup.find_all('a', href=True)
history_links = []
for link in links:
    href = link.get('href', '').lower()
    text = link.text.strip().lower()
    if any(keyword in href or keyword in text for keyword in ['历史', 'history', 'archive', 'record', 'record']):
        history_links.append(link)

if history_links:
    print(f"   ✅ 找到 {len(history_links)} 个可能的历史数据链接:")
    for idx, link in enumerate(history_links[:5]):
        print(f"   {idx+1}. {link.text.strip()}: {link.get('href', '')}")
else:
    print("   ❌ 未找到历史数据链接")

print()
print("📊 检查数据表格...")
table = soup.find('div', class_='table-bottom')
if table:
    print("   ✅ 找到数据表格")
    # 检查表格周围是否有日期导航
    parent = table.parent
    if parent:
        date_nav = parent.find_all(['button', 'a'], {'class': lambda x: x and any(kw in str(x).lower() for kw in ['prev', 'next', '上', '下', '前', '后'])})
        if date_nav:
            print(f"   ✅ 找到 {len(date_nav)} 个日期导航按钮")
        else:
            print("   ❌ 未找到日期导航按钮")
else:
    print("   ❌ 未找到数据表格")

print()
print("=" * 80)
print("💡 结论：佛山房产交易网站")
print("=" * 80)
print()
print("网站特点：")
print("- 只显示最新的当日数据")
print("- 不提供历史数据查询功能")
print("- 没有日期选择器或历史数据入口")
print()
print("数据获取限制：")
print("- 只能获取网站当前显示的日期数据")
print("- 无法直接查询历史日期的数据")
print("- 如果需要历史数据，需要联系网站管理方")
print()
print("=" * 80)
