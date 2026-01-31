#!/usr/bin/env python3
"""
佛山房产交易数据定时监控脚本
功能：
1. 监控佛山房产交易网站
2. 生成Excel表格
3. 上传到对象存储
4. 生成下载链接
"""
import os
import json
import requests
from bs4 import BeautifulSoup
from datetime import datetime
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from coze_coding_dev_sdk.s3 import S3SyncStorage

def monitor_data():
    """监控数据"""
    url = "https://fsfc.fszj.foshan.gov.cn/"

    print(f"🔗 正在监控: {url}")

    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    response = requests.get(url, headers=headers, timeout=30)
    response.encoding = 'utf-8'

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

    # 查找数据日期
    date_element = soup.find('div', class_='time')
    website_date = date_element.text.strip().replace('数据', '') if date_element else 'N/A'

    # 解析数据
    data = {
        "监控时间": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "数据来源": "https://fsfc.fszj.foshan.gov.cn/",
        "数据日期": website_date,
        "商品住房成交数据": {}
    }

    temp_data = {}

    for row in rows:
        house_type = row.get('house_type')
        area_id = row.get('area_id')
        tds = row.find_all('td')

        if len(tds) >= 6:
            house_num = tds[2].text.strip()
            house_area = tds[3].text.strip()

            region = area_mapping.get(area_id, f"区域{area_id}")
            house_type_name = type_mapping.get(house_type, f"类型{house_type}")

            if region not in temp_data:
                temp_data[region] = {}

            temp_data[region][house_type_name] = {
                "套数": int(house_num) if house_num.isdigit() else house_num,
                "面积": house_area,
                "单位": "平方米"
            }

    # 整理数据
    for region in ["全市", "禅城区", "南海区", "顺德区", "三水区", "高明区"]:
        if region in temp_data:
            data["商品住房成交数据"][region] = temp_data[region]

    print(f"✅ 监控完成，获取到 {len(data['商品住房成交数据'])} 个区域的数据")
    return data

def generate_excel(data):
    """生成Excel"""
    workspace_path = os.getenv("COZE_WORKSPACE_PATH", "/workspace/projects")
    excel_file = os.path.join(workspace_path, "tmp", f"fangchan_data_{datetime.now().strftime('%Y%m%d')}.xlsx")

    print(f"📊 正在生成Excel...")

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

                    cell = ws.cell(row=row_num, column=1, value=region)
                    cell.alignment = cell_alignment
                    cell.border = border

                    cell = ws.cell(row=row_num, column=2, value=house_type)
                    cell.alignment = cell_alignment
                    cell.border = border

                    cell = ws.cell(row=row_num, column=3, value=house_data['套数'])
                    cell.alignment = cell_alignment
                    cell.border = border

                    cell = ws.cell(row=row_num, column=4, value=house_data['面积'])
                    cell.alignment = Alignment(horizontal='right', vertical='center')
                    cell.border = border

                    cell = ws.cell(row=row_num, column=5, value=house_data['单位'])
                    cell.alignment = cell_alignment
                    cell.border = border

                    cell = ws.cell(row=row_num, column=6, value="")
                    cell.border = border

                    row_num += 1

    # 保存文件
    os.makedirs(os.path.dirname(excel_file), exist_ok=True)
    wb.save(excel_file)

    print(f"✅ Excel已生成: {excel_file}")
    return excel_file

def upload_to_storage(excel_file):
    """上传到对象存储"""
    print(f"📤 正在上传到对象存储...")

    try:
        # 初始化对象存储
        storage = S3SyncStorage(
            endpoint_url=os.getenv("COZE_BUCKET_ENDPOINT_URL"),
            access_key="",
            secret_key="",
            bucket_name=os.getenv("COZE_BUCKET_NAME"),
            region="cn-beijing",
        )

        # 上传文件
        with open(excel_file, 'rb') as f:
            file_content = f.read()

        file_name = f"fangchan/fangchan_data_{datetime.now().strftime('%Y%m%d')}.xlsx"
        key = storage.upload_file(
            file_content=file_content,
            file_name=file_name,
            content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

        # 生成签名URL（7天有效）
        signed_url = storage.generate_presigned_url(
            key=key,
            expire_time=604800  # 7天
        )

        print(f"✅ 上传成功！")
        print(f"   对象Key: {key}")

        return signed_url

    except Exception as e:
        print(f"❌ 上传失败: {str(e)}")
        return None

def display_summary(data):
    """显示数据摘要"""
    print("\n" + "=" * 80)
    print("📊 佛山房产交易数据监控报告")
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

def main():
    """主函数"""
    print("=" * 80)
    print("🚀 佛山房产交易数据定时监控")
    print("=" * 80)
    print()

    try:
        # 1. 监控数据
        data = monitor_data()

        # 2. 生成Excel
        excel_file = generate_excel(data)

        # 3. 上传到对象存储
        download_url = upload_to_storage(excel_file)

        # 4. 显示摘要
        display_summary(data)

        # 5. 输出下载链接
        if download_url:
            print()
            print("=" * 80)
            print("✅ 监控完成！")
            print("=" * 80)
            print()
            print("📥 下载链接（7天内有效）：")
            print(f"   {download_url}")
            print()
            print("💡 使用方法：")
            print("   1. 点击上面的链接，或在浏览器中打开")
            print("   2. 文件会自动下载到你的电脑")
            print("   3. 文件名: fangchan_data_YYYYMMDD.xlsx")
            print()
            print("=" * 80)
        else:
            print()
            print("❌ 上传失败，请检查网络连接")

    except Exception as e:
        print(f"❌ 监控失败: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
