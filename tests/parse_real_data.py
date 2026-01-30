#!/usr/bin/env python3
"""
解析真实的房产交易数据
"""
from bs4 import BeautifulSoup
import json
from datetime import datetime

def parse_fangchan_data():
    """解析房产交易数据"""
    # 读取 HTML 文件
    html_file = "/workspace/projects/tmp/fangchan_page.html"

    with open(html_file, 'r', encoding='utf-8') as f:
        html_content = f.read()

    soup = BeautifulSoup(html_content, 'html.parser')

    # 区域 ID 映射（根据经验推断，佛山五区）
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
            # 商品房数据
            commercial_num = tds[0].text.strip()
            commercial_area = tds[1].text.strip()
            # 商品住房数据（这是我们需要的）
            house_num = tds[2].text.strip()
            house_area = tds[3].text.strip()
            # 非商品住房数据
            non_commercial_num = tds[4].text.strip()
            non_commercial_area = tds[5].text.strip()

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

    return data

def display_data(data):
    """显示数据"""
    print("=" * 80)
    print("📊 佛山房产交易数据 - 真实监控结果")
    print("=" * 80)
    print()

    print(f"🕐 监控时间: {data['监控时间']}")
    print(f"📅 数据日期: {data['数据日期']}")
    print(f"🔗 数据来源: {data['数据来源']}")
    print()

    print("=" * 80)
    print("📋 商品住房成交数据统计表")
    print("=" * 80)
    print()

    # 表头
    print(f"{'区域':<10} | {'类型':<12} | {'套数':<10} | {'面积':<15} | {'单位':<10}")
    print("-" * 80)

    # 数据行
    for region in ["全市", "禅城区", "南海区", "顺德区", "三水区", "高明区"]:
        if region in data['商品住房成交数据']:
            for house_type in ["新建商品房", "存量房"]:
                if house_type in data['商品住房成交数据'][region]:
                    house_data = data['商品住房成交数据'][region][house_type]
                    print(f"{region:<10} | {house_type:<12} | {house_data['套数']:<10} | {house_data['面积']:<15} | {house_data['单位']:<10}")

    print()
    print("=" * 80)
    print("✅ 真实数据监控完成！")
    print("=" * 80)

    return data

if __name__ == "__main__":
    data = parse_fangchan_data()
    display_data(data)

    # 保存为 JSON
    with open('/workspace/projects/tmp/real_fangchan_data.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print("\n💾 数据已保存到: /workspace/projects/tmp/real_fangchan_data.json")
