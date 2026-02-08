#!/usr/bin/env python3
"""
简单的HTTP接口 - 接收定时请求并保存数据
可以配置外部服务定时调用
"""
import os
import json
from datetime import datetime
import requests
from bs4 import BeautifulSoup
from flask import Flask, jsonify

app = Flask(__name__)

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

        return data

    except Exception as e:
        return {"error": str(e)}

def save_data(data):
    """保存数据到文件"""
    workspace_path = os.getenv("COZE_WORKSPACE_PATH", "/workspace/projects")
    tmp_dir = os.path.join(workspace_path, "tmp")
    os.makedirs(tmp_dir, exist_ok=True)

    # 1. 按日期保存
    date_str = datetime.now().strftime("%Y-%m-%d")
    data_file = os.path.join(tmp_dir, f"fangchan_data_{date_str}.json")
    with open(data_file, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    # 2. 保存最新数据
    latest_file = os.path.join(tmp_dir, "latest_fangchan_data.json")
    with open(latest_file, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    # 3. 保存到历史记录
    history_file = os.path.join(tmp_dir, "fangchan_history.json")
    history = []
    if os.path.exists(history_file):
        with open(history_file, 'r', encoding='utf-8') as f:
            history = json.load(f)
    history.append({
        "日期": date_str,
        "监控时间": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "数据": data
    })
    with open(history_file, 'w', encoding='utf-8') as f:
        json.dump(history, f, ensure_ascii=False, indent=2)

    return data_file

@app.route('/monitor', methods=['GET'])
def monitor():
    """监控接口 - 获取并保存数据"""
    try:
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 收到监控请求...")

        # 获取数据
        data = get_fangchan_data()

        if "error" in data:
            return jsonify({"success": False, "error": data["error"]}), 500

        # 保存数据
        data_file = save_data(data)

        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] ✅ 监控完成！数据已保存: {data_file}")

        return jsonify({
            "success": True,
            "message": "数据已保存",
            "file": data_file,
            "data": data
        })

    except Exception as e:
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] ❌ 监控失败: {str(e)}")
        return jsonify({"success": False, "error": str(e)}), 500

@app.route('/health', methods=['GET'])
def health():
    """健康检查"""
    return jsonify({"status": "ok", "service": "佛山房产数据监控"})

@app.route('/latest', methods=['GET'])
def latest():
    """获取最新数据"""
    try:
        workspace_path = os.getenv("COZE_WORKSPACE_PATH", "/workspace/projects")
        latest_file = os.path.join(workspace_path, "tmp", "latest_fangchan_data.json")

        if os.path.exists(latest_file):
            with open(latest_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            return jsonify(data)
        else:
            return jsonify({"error": "暂无数据"}), 404

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/history', methods=['GET'])
def history():
    """获取历史数据"""
    try:
        workspace_path = os.getenv("COZE_WORKSPACE_PATH", "/workspace/projects")
        history_file = os.path.join(workspace_path, "tmp", "fangchan_history.json")

        if os.path.exists(history_file):
            with open(history_file, 'r', encoding='utf-8') as f:
                history = json.load(f)
            return jsonify(history)
        else:
            return jsonify({"error": "暂无历史数据"}), 404

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    print("=" * 80)
    print("🚀 佛山房产交易数据监控服务")
    print("=" * 80)
    print(f"⏰ 启动时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("🌐 接口地址: http://0.0.0.0:5001")
    print("📊 监控接口: http://0.0.0.0:5001/monitor")
    print("🔍 健康检查: http://0.0.0.0:5001/health")
    print("📄 最新数据: http://0.0.0.0:5001/latest")
    print("📜 历史数据: http://0.0.0.0:5001/history")
    print("=" * 80)
    print()
    print("💡 定时调用方式：")
    print("   使用外部定时服务（如 EasyCron）每天早上9点调用：")
    print("   http://YOUR_DOMAIN:5001/monitor")
    print()
    print("=" * 80)
    print()

    app.run(host='0.0.0.0', port=5001)
