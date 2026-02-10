#!/usr/bin/env python3
"""
生成Excel报告脚本
"""
import json
import sys
import os
from datetime import datetime
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side

def generate_excel(json_file):
    """从JSON文件生成Excel"""
    
    # 读取数据
    with open(json_file, 'r', encoding='utf-8') as f:
        result = json.load(f)
    
    if not result.get('success'):
        print("❌ 数据获取失败，无法生成Excel")
        return False
    
    data = result['data']
    date_str = datetime.now().strftime('%Y%m%d')
    output_file = f'fangchan_data_{date_str}.xlsx'
    
    print(f"📝 正在生成Excel文件: {output_file}")
    
    # 创建工作簿
    wb = Workbook()
    ws = wb.active
    ws.title = '房产交易数据'
    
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
    title_cell.value = '佛山市房产交易数据监控报告'
    title_cell.font = Font(name='微软雅黑', size=16, bold=True)
    title_cell.alignment = Alignment(horizontal='center', vertical='center')
    
    # 写入基本信息
    ws['A3'] = '监控时间'
    ws['B3'] = data.get('监控时间', 'N/A')
    ws['A4'] = '数据来源'
    ws['B4'] = data.get('数据来源', 'N/A')
    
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
    for region in ['全市', '禅城区', '南海区', '顺德区', '三水区', '高明区']:
        if region in data.get('商品住房成交数据', {}):
            region_data = data['商品住房成交数据'][region]
            
            for house_type in ['新建商品房', '存量房']:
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
                    cell = ws.cell(row=row_num, column=6, value='')
                    cell.border = border
                    
                    row_num += 1
    
    # 保存文件
    wb.save(output_file)
    print(f"✅ Excel文件已生成: {output_file}")
    return True

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("用法: python3 generate_excel.py <json_file>")
        sys.exit(1)
    
    json_file = sys.argv[1]
    success = generate_excel(json_file)
    sys.exit(0 if success else 1)
