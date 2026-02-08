#!/usr/bin/env python3
"""
最简单的监控脚本 - 每天早上9点自动运行
只负责监控数据并保存到本地JSON文件
"""
import os
import json
import time
from datetime import datetime
import schedule
import requests
from bs4 import BeautifulSoup

def monitor_data():
    """监控佛山房产交易数据"""
    url = "https://fsfc.fszj.foshan.gov.cn/"

    try:
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 开始监控...")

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

        # 保存数据到文件（按日期命名）
        workspace_path = os.getenv("COZE_WORKSPACE_PATH", "/workspace/projects")
        tmp_dir = os.path.join(workspace_path, "tmp")
        os.makedirs(tmp_dir, exist_ok=True)

        date_str = datetime.now().strftime("%Y-%m-%d")
        data_file = os.path.join(tmp_dir, f"fangchan_data_{date_str}.json")

        with open(data_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        # 同时更新最新数据
        latest_file = os.path.join(tmp_dir, "latest_fangchan_data.json")
        with open(latest_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        # 保存到历史记录
        history_file = os.path.join(tmp_dir, "fangchan_history.json")
        history = []
        if os.path.exists(history_file):
            with open(history_file, 'r', encoding='utf-8') as f:
                history = json.load(f)
        history.append({
            "日期": date_str,
            "监控时间": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "数据文件": data_file,
            "数据": data
        })
        with open(history_file, 'w', encoding='utf-8') as f:
            json.dump(history, f, ensure_ascii=False, indent=2)

        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] ✅ 监控完成！数据已保存到: {data_file}")
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 📊 共获取 {len(data['商品住房成交数据'])} 个区域的数据")

        return data

    except Exception as e:
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] ❌ 监控失败: {str(e)}")
        return None

def main():
    """主函数 - 持续运行，每天9点执行"""
    print("=" * 80)
    print("🚀 佛山房产交易数据自动监控服务")
    print("=" * 80)
    print(f"⏰ 启动时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("📅 执行时间: 每天 09:00")
    print("📁 数据保存: tmp/fangchan_data_YYYY-MM-DD.json")
    print("=" * 80)
    print()

    # 每天早上9点执行
    schedule.every().day.at("09:00").do(monitor_data)

    # 立即执行一次（测试）
    print("🔍 立即执行一次测试...")
    monitor_data()
    print()
    print("=" * 80)
    print("⏰ 等待下次执行（每天 09:00）...")
    print("=" * 80)
    print()

    # 持续运行
    while True:
        schedule.run_pending()
        time.sleep(60)  # 每分钟检查一次

if __name__ == "__main__":
    main()
