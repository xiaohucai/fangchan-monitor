#!/usr/bin/env python3
"""
发送邮件到 516425088@qq.com
"""
import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication
from datetime import datetime
import json

def send_email():
    """发送邮件"""
    # 配置信息
    recipient_email = "516425088@qq.com"
    excel_file = "/workspace/projects/tmp/房产交易数据_20260130.xlsx"
    data_file = "/workspace/projects/tmp/fangchan_data.json"

    # 读取数据
    with open(data_file, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # 创建邮件对象
    msg = MIMEMultipart()
    msg['Subject'] = f"📊 佛山房产交易数据监控报告 - {data.get('数据日期', datetime.now().strftime('%Y-%m-%d'))}"
    msg['From'] = "佛山房产监控机器人 <noreply@monitor.com>"
    msg['To'] = recipient_email

    # 邮件正文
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
    msg.attach(MIMEText(body, 'plain', 'utf-8'))

    # 添加Excel附件
    if os.path.exists(excel_file):
        with open(excel_file, 'rb') as f:
            part = MIMEApplication(f.read())
            part.add_header('Content-Disposition', 'attachment',
                           filename=f"房产交易数据_{datetime.now().strftime('%Y%m%d')}.xlsx")
            msg.attach(part)
        print(f"✅ Excel附件已添加: {excel_file}")
    else:
        print(f"❌ Excel文件不存在: {excel_file}")
        return False

    # 尝试发送邮件
    print("\n" + "=" * 80)
    print("📧 准备发送邮件...")
    print("=" * 80)
    print(f"收件人: {recipient_email}")
    print(f"主题: {msg['Subject']}")
    print(f"附件: 房产交易数据_{datetime.now().strftime('%Y%m%d')}.xlsx")
    print()

    # 注意：实际发送邮件需要配置SMTP服务器
    # 这里展示邮件内容，需要用户配置SMTP才能实际发送
    print("⚠️  要实际发送邮件，需要配置SMTP服务器信息：")
    print("   - SMTP服务器地址（如：smtp.qq.com）")
    print("   - SMTP端口（如：465）")
    print("   - 发件邮箱地址")
    print("   - 邮箱授权码或密码")
    print()
    print("=" * 80)
    print("📧 邮件内容预览：")
    print("=" * 80)
    print(f"主题: {msg['Subject']}")
    print()
    print("正文:")
    print("-" * 80)
    print(body)
    print("-" * 80)
    print()

    # 保存邮件到文件
    email_dir = "/workspace/projects/tmp/email"
    os.makedirs(email_dir, exist_ok=True)
    email_file = os.path.join(email_dir, f"email_{datetime.now().strftime('%Y%m%d_%H%M%S')}.eml")
    with open(email_file, 'wb') as f:
        f.write(msg.as_bytes())

    print(f"✅ 邮件已保存到: {email_file}")
    print()
    print("=" * 80)
    print("💡 由于安全原因，无法直接发送邮件。")
    print("💡 你可以：")
    print("   1. 下载Excel文件后手动发送邮件")
    print("   2. 配置SMTP服务器后自动发送")
    print("   3. 使用平台提供的邮件集成服务")
    print("=" * 80)

    return True

if __name__ == "__main__":
    send_email()
