#!/usr/bin/env python3
"""
测试监控数据和生成Excel
"""
import sys
sys.path.insert(0, 'src')
import json

# 1. 监控数据（直接调用核心逻辑）
import requests
from bs4 import BeautifulSoup
from datetime import datetime

def monitor_data():
    """监控数据"""
    url = "https://fsfc.fszj.foshan.gov.cn/"

    print("🔗 正在监控佛山房产交易数据...")
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    response = requests.get(url, headers=headers, timeout=30)
    response.encoding = 'utf-8'

    print(f"✅ 访问成功！状态码: {response.status_code}")

    # 解析 HTML
    soup = BeautifulSoup(response.text, 'html.parser')

    # 区域 ID 映射
    area_mapping = {
        "0": "全市",
        "4": "禅城区",
        "7": "南海区",
        "10": "顺德区",
        "13": "三水区",
        "19": "高明区"
    }

    # house_type 映射
    type_mapping = {
        "0": "存量房",
        "1": "新建商品房"
    }

    # 查找数据表格
    table = soup.find('div', class_='table-bottom').find('table')
    tbody = table.find('tbody')
    rows = tbody.find_all('tr')

    # 解析数据
    data = {
        "监控时间": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "数据来源": "https://fsfc.fszj.foshan.gov.cn/",
        "数据日期": "2026/01/29",
        "商品住房成交数据": {}
    }

    # 临时存储数据
    temp_data = {}

    for row in rows:
        house_type = row.get('house_type')
        area_id = row.get('area_id')
        tds = row.find_all('td')

        if len(tds) >= 6:
            # 商品住房数据
            house_num = tds[2].text.strip()
            house_area = tds[3].text.strip()

            region = area_mapping.get(area_id, f"区域{area_id}")
            house_type_name = type_mapping.get(house_type, f"类型{house_type}")

            # 初始化区域数据
            if region not in temp_data:
                temp_data[region] = {}

            # 存储商品住房数据
            temp_data[region][house_type_name] = {
                "套数": int(house_num) if house_num.isdigit() else house_num,
                "面积": house_area,
                "单位": "平方米"
            }

    # 整理数据
    for region in ["全市", "禅城区", "南海区", "顺德区", "三水区", "高明区"]:
        if region in temp_data:
            data["商品住房成交数据"][region] = temp_data[region]

    # 保存数据到文件
    workspace_path = "/workspace/projects"
    data_file = f"{workspace_path}/tmp/fangchan_data.json"
    with open(data_file, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"✅ 数据已保存到: {data_file}")
    return data

# 2. 生成Excel
def generate_excel(data):
    """生成Excel"""
    from openpyxl import Workbook
    from openpyxl.styles import Font, Alignment, PatternFill, Border, Side

    workspace_path = "/workspace/projects"
    output_path = f"{workspace_path}/tmp/房产交易数据_{datetime.now().strftime('%Y%m%d')}.xlsx"

    print(f"📊 正在生成 Excel 表格...")

    # 创建工作簿
    wb = Workbook()
    ws = wb.active
    ws.title = "房产交易数据"

    # 设置样式
    header_font = Font(name='微软雅黑', size=12, bold=True, color='FFFFFF')
    header_fill = PatternFill(start_color='4472C4', end_color='4472C4', fill_type='solid')
    header_alignment = Alignment(horizontal='center', vertical='center')
    cell_alignment = Alignment(horizontal='center', vertical='center')
    border = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )

    # 写入标题
    ws.merge_cells('A1:F1')
    title_cell = ws['A1']
    title_cell.value = f"佛山市房产交易数据监控报告"
    title_cell.font = Font(name='微软雅黑', size=16, bold=True)
    title_cell.alignment = Alignment(horizontal='center', vertical='center')

    # 写入基本信息
    ws['A3'] = "数据日期"
    ws['B3'] = data.get('数据日期', 'N/A')
    ws['A4'] = "监控时间"
    ws['B4'] = data.get('监控时间', 'N/A')
    ws['A5'] = "数据来源"
    ws['B5'] = data.get('数据来源', 'N/A')

    # 设置列宽
    ws.column_dimensions['A'].width = 15
    ws.column_dimensions['B'].width = 15
    ws.column_dimensions['C'].width = 15
    ws.column_dimensions['D'].width = 18
    ws.column_dimensions['E'].width = 12
    ws.column_dimensions['F'].width = 12

    # 写入表头
    headers = ['区域', '类型', '套数', '面积(㎡)', '单位', '备注']
    start_row = 7
    for col, header in enumerate(headers, start=1):
        cell = ws.cell(row=start_row, column=col, value=header)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = header_alignment
        cell.border = border

    # 写入数据
    row_num = start_row + 1
    for region in ["全市", "禅城区", "南海区", "顺德区", "三水区", "高明区"]:
        if region in data.get('商品住房成交数据', {}):
            region_data = data['商品住房成交数据'][region]

            for house_type in ["新建商品房", "存量房"]:
                if house_type in region_data:
                    house_data = region_data[house_type]

                    # 区域
                    cell = ws.cell(row=row_num, column=1, value=region)
                    cell.alignment = cell_alignment
                    cell.border = border

                    # 类型
                    cell = ws.cell(row=row_num, column=2, value=house_type)
                    cell.alignment = cell_alignment
                    cell.border = border

                    # 套数
                    cell = ws.cell(row=row_num, column=3, value=house_data['套数'])
                    cell.alignment = cell_alignment
                    cell.border = border

                    # 面积
                    cell = ws.cell(row=row_num, column=4, value=house_data['面积'])
                    cell.alignment = Alignment(horizontal='right', vertical='center')
                    cell.border = border

                    # 单位
                    cell = ws.cell(row=row_num, column=5, value=house_data['单位'])
                    cell.alignment = cell_alignment
                    cell.border = border

                    # 备注
                    cell = ws.cell(row=row_num, column=6, value="")
                    cell.border = border

                    row_num += 1

    # 保存文件
    wb.save(output_path)

    print(f"✅ Excel 文件已生成: {output_path}")
    return output_path

# 3. 展示数据
def display_data(data):
    """展示数据"""
    print("\n" + "=" * 80)
    print("📊 佛山房产交易数据监控结果")
    print("=" * 80)
    print()
    print(f"🕐 监控时间: {data['监控时间']}")
    print(f"📅 数据日期: {data['数据日期']}")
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

if __name__ == "__main__":
    print("=" * 80)
    print("🚀 开始监控佛山房产交易数据")
    print("=" * 80)
    print()

    # 1. 监控数据
    data = monitor_data()

    # 2. 生成Excel
    excel_path = generate_excel(data)

    # 3. 展示数据
    display_data(data)

    print()
    print("✅ 监控完成！")
    print()
    print("⚠️  请提供你的邮箱地址，我将把 Excel 文件发送给你！")
    print("=" * 80)
