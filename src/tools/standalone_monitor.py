#!/usr/bin/env python3
"""
独立监控脚本 - 可作为Coze工作流节点使用
"""
import os
import json
from datetime import datetime
import requests
from bs4 import BeautifulSoup

def main():
    """主函数 - 获取房产数据并保存"""
    url = "https://fsfc.fszj.foshan.gov.cn/"

    try:
        # 获取数据
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        response = requests.get(url, headers=headers, timeout=30)
        response.encoding = 'utf-8'

        # 解析数据
        soup = BeautifulSoup(response.text, 'html.parser')
        area_mapping = {"0": "全市", "4": "禅城区", "7": "南海区", "10": "顺德区", "13": "三水区", "19": "高明区"}
        type_mapping = {"0": "存量房", "1": "新建商品房"}

        table = soup.find('div', class_='table-bottom').find('table')
        tbody = table.find('tbody')
        rows = tbody.find_all('tr')

        data = {
            "监控时间": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "数据来源": "https://fsfc.fszj.foshan.gov.cn/",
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

        for region in ["全市", "禅城区", "南海区", "顺德区", "三水区", "高明区"]:
            if region in temp_data:
                data["商品住房成交数据"][region] = temp_data[region]

        # 保存数据
        workspace_path = os.getenv("COZE_WORKSPACE_PATH", "/workspace/projects")
        date_str = datetime.now().strftime("%Y-%m-%d")
        data_file = os.path.join(workspace_path, "tmp", f"fangchan_data_{date_str}.json")
        os.makedirs(os.path.dirname(data_file), exist_ok=True)

        with open(data_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        return {
            "success": True,
            "message": "数据已保存",
            "file": data_file,
            "data": data
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }

if __name__ == "__main__":
    result = main()
    print(json.dumps(result, ensure_ascii=False, indent=2))
