#!/usr/bin/env python3
"""
测试发送邮件
"""
import sys
sys.path.insert(0, 'src')
import os

# 简单测试邮件发送
def test_email_preparation():
    """测试邮件准备"""
    excel_file = "/workspace/projects/tmp/房产交易数据_20260130.xlsx"
    data_file = "/workspace/projects/tmp/fangchan_data.json"

    import json
    from datetime import datetime

    # 读取数据
    with open(data_file, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # 生成邮件内容
    subject = f"📊 佛山房产交易数据监控报告 - {data.get('数据日期', datetime.now().strftime('%Y-%m-%d'))}"

    body_lines = [
        f"📅 数据日期：{data.get('数据日期', 'N/A')}",
        f"🕐 监控时间：{data.get('监控时间', 'N/A')}",
        f"🔗 数据来源：{data.get('数据来源', 'N/A')}",
        "",
        "📊 商品住房成交数据摘要：",
        ""
    ]

    for region in ["全市", "禅城区", "南海区", "顺德区", "三水区", "高明区"]:
        if region in data.get('商品住房成交数据', {}):
            region_data = data['商品住房成交数据'][region]
            body_lines.append(f"\n【{region}】")
            for house_type in ["新建商品房", "存量房"]:
                if house_type in region_data:
                    house_data = region_data[house_type]
                    body_lines.append(f"  • {house_type}: {house_data['套数']}套, {house_data['面积']}㎡")

    body_lines.extend([
        "",
        "📎 详细的Excel表格已作为附件发送，请查收！",
        "",
        "本邮件由智能监控机器人自动发送。",
        "---"
    ])

    body = "\n".join(body_lines)

    print("=" * 80)
    print("📧 邮件内容")
    print("=" * 80)
    print()
    print(f"主题: {subject}")
    print(f"收件人: 516425088@qq.com")
    print(f"附件: 房产交易数据_{datetime.now().strftime('%Y%m%d')}.xlsx")
    print()
    print("正文:")
    print("-" * 80)
    print(body)
    print("-" * 80)
    print()
    print(f"✅ Excel文件大小: {os.path.getsize(excel_file)} 字节")
    print("=" * 80)

if __name__ == "__main__":
    test_email_preparation()
