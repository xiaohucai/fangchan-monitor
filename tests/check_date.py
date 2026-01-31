#!/usr/bin/env python3
"""
检查网站显示的数据日期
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

# 查找数据日期显示
date_element = soup.find('div', class_='time')

if date_element:
    website_date = date_element.text.strip()
    print(f"📅 网站显示的数据日期: {website_date}")
else:
    # 尝试其他方式查找日期
    print("🔍 正在查找数据日期...")
    # 查找包含日期信息的元素
    for text in soup.find_all(text=True):
        if '20' in text and '/' in text and len(text.strip()) < 20:
            print(f"  找到日期: {text.strip()}")
