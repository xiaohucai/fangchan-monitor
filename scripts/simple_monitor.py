#!/usr/bin/env python3
"""
简化版监控脚本 - 适用于GitHub Actions
不依赖对象存储，直接输出JSON
"""
import json
import sys
from datetime import datetime
import requests
from bs4 import BeautifulSoup

def get_fangchan_data():
    """获取佛山房产交易数据"""
    url = "https://fsfc.fszj.foshan.gov.cn/"

    try:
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

        # 解析数据
        data = {
            "监控时间": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "数据来源": "https://fsfc.fszj.foshan.gov.cn/",
            "商品住房成交数据": {}
        }

        # 临时存储数据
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

        return {
            "success": True,
            "message": "数据获取成功",
            "data": data
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }

if __name__ == "__main__":
    result = get_fangchan_data()
    print(json.dumps(result, ensure_ascii=False, indent=2))
    sys.exit(0 if result.get("success") else 1)
