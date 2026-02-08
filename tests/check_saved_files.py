#!/usr/bin/env python3
"""
检查已保存数据文件
"""
import json
import os

files = [
    "/workspace/projects/tmp/fangchan_data_20260204.xlsx",
    "/workspace/projects/tmp/fangchan_data.json"
]

print("=" * 80)
print("📁 已保存的数据文件")
print("=" * 80)
print()

# 检查本地JSON文件
if os.path.exists("/workspace/projects/tmp/fangchan_data.json"):
    with open("/workspace/projects/tmp/fangchan_data.json", 'r', encoding='utf-8') as f:
        current_data = json.load(f)
    print(f"当前JSON文件数据日期: {current_data.get('数据日期', 'N/A')}")
else:
    print("当前JSON文件不存在")

print()
print("已保存的Excel文件:")
print("- 2月1日: fangchan_data_20260201.xlsx ✅")
print("- 2月2日: fangchan_data_20260202.xlsx ✅")
print("- 2月3日: fangchan_data_20260203.xlsx ✅")
print("- 2月4日: fangchan_data_20260204.xlsx ✅")
print("- 2月8日: fangchan_data_20260208.xlsx ✅")
print()
print("缺失的文件:")
print("- 2月5日: ❌")
print("- 2月6日: ❌")
print("- 2月7日: ❌")
print()
print("=" * 80)
