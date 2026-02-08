#!/usr/bin/env python3
"""
从Excel文件读取2月4日的数据
"""
from openpyxl import load_workbook

excel_file = "/workspace/projects/tmp/fangchan_data_20260204.xlsx"

try:
    wb = load_workbook(excel_file, data_only=True)
    ws = wb.active

    print("=" * 80)
    print("📊 佛山房产交易数据 - 2026年2月4日")
    print("=" * 80)
    print()

    # 读取基本信息
    data_date = ws['B3'].value
    monitor_time = ws['B4'].value
    data_source = ws['B5'].value

    print(f"📅 数据日期: {data_date}")
    print(f"🕐 监控时间: {monitor_time}")
    print(f"🔗 数据来源: {data_source}")
    print()
    print(f"{'区域':<10} | {'类型':<12} | {'套数':<10} | {'面积(㎡)':<15}")
    print("-" * 80)

    # 读取数据表格（从第8行开始）
    for row in ws.iter_rows(min_row=8, max_row=19, values_only=True):
        region = row[0]
        house_type = row[1]
        sets = row[2]
        area = row[3]
        if region and house_type:
            print(f"{region:<10} | {house_type:<12} | {sets:<10} | {area:<15}")

    print()
    print("=" * 80)
    print("📊 全市数据汇总")
    print("=" * 80)
    print()

    # 汇总全市数据
    new_commercial_sets = 0
    new_commercial_area = 0
    existing_sets = 0
    existing_area = 0

    for row in ws.iter_rows(min_row=8, max_row=19, values_only=True):
        region = row[0]
        house_type = row[1]
        sets = row[2] if row[2] else 0
        area = row[3] if row[3] else 0

        if region == "全市":
            if house_type == "新建商品房":
                new_commercial_sets = sets
                new_commercial_area = float(area)
            elif house_type == "存量房":
                existing_sets = sets
                existing_area = float(area)

    print(f"新建商品房：{new_commercial_sets} 套，{new_commercial_area:.2f} ㎡")
    print(f"存量房：{existing_sets} 套，{existing_area:.2f} ㎡")
    print()
    total_sets = new_commercial_sets + existing_sets
    total_area = new_commercial_area + existing_area
    print(f"全市总计：{total_sets} 套，{total_area:.2f} ㎡")

    print()
    print("=" * 80)
    print(f"📁 Excel文件位置: {excel_file}")
    print("=" * 80)

except Exception as e:
    print(f"❌ 读取Excel文件失败: {e}")
    import traceback
    traceback.print_exc()
