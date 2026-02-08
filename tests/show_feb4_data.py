#!/usr/bin/env python3
"""
提取2月4日已保存的数据
"""
import json
from datetime import datetime

# 读取已保存的2月4日数据
with open('/workspace/projects/tmp/fangchan_data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print("=" * 80)
print("📊 佛山房产交易数据 - 2026年2月4日")
print("=" * 80)
print()
print(f"📅 数据日期: {data.get('数据日期', 'N/A')}")
print(f"🕐 监控时间: {data.get('监控时间', 'N/A')}")
print()
print(f"{'区域':<10} | {'类型':<12} | {'套数':<10} | {'面积(㎡)':<15}")
print("-" * 80)

for region in ["全市", "禅城区", "南海区", "顺德区", "三水区", "高明区"]:
    if region in data.get('商品住房成交数据', {}):
        for house_type in ["新建商品房", "存量房"]:
            if house_type in data['商品住房成交数据'][region]:
                house_data = data['商品住房成交数据'][region][house_type]
                print(f"{region:<10} | {house_type:<12} | {house_data['套数']:<10} | {house_data['面积']:<15}")

print()
print("=" * 80)
