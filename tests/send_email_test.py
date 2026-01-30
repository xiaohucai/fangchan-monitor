#!/usr/bin/env python3
"""
发送邮件测试 - 将Excel文件发送到指定邮箱
"""
import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication
from datetime import datetime
import json

def send_email_with_attachment():
    """发送邮件（带Excel附件）"""
    # 配置信息
    recipient_email = "516425088@qq.com"  # 收件人邮箱
    excel_file = "/workspace/projects/tmp/房产交易数据_20260130.xlsx"
    data_file = "/workspace/projects/tmp/fangchan_data.json"

    # 读取数据用于生成邮件正文
    with open(data_file, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # 创建邮件对象
    msg = MIMEMultipart()
    msg['Subject'] = f"📊 佛山房产交易数据监控报告 - {data.get('数据日期', datetime.now().strftime('%Y-%m-%d'))}"
    msg['From'] = "佛山房产监控机器人 <noreply@monitor.com>"
    msg['To'] = recipient_email

    # 邮件正文（HTML格式）
    html_template = """
    <html>
    <head>
        <meta charset="utf-8">
        <style>
            body {{ font-family: '微软雅黑', Arial, sans-serif; }}
            .header {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 20px; border-radius: 10px; }}
            .content {{ padding: 20px; background: #f5f5f5; }}
            .table-container {{ margin-top: 20px; }}
            table {{ border-collapse: collapse; width: 100%; background: white; }}
            th {{ background: #4472C4; color: white; padding: 12px; text-align: center; }}
            td {{ padding: 10px; text-align: center; border-bottom: 1px solid #ddd; }}
            tr:hover {{ background-color: #f5f5f5; }}
            .footer {{ margin-top: 20px; padding: 15px; background: #e9ecef; border-radius: 5px; }}
        </style>
    </head>
    <body>
        <div class="header">
            <h1>🏠 佛山市房产交易数据监控报告</h1>
            <p>数据日期：{data_date} | 监控时间：{monitor_time}</p>
        </div>

        <div class="content">
            <h2>📊 商品住房成交数据统计</h2>
            <div class="table-container">
                <table>
                    <tr>
                        <th>区域</th>
                        <th>类型</th>
                        <th>套数</th>
                        <th>面积(㎡)</th>
                    </tr>
    """.format(data_date=data.get('数据日期', 'N/A'), monitor_time=data.get('监控时间', 'N/A'))

    # 添加数据行
    rows = ""
    for region in ["全市", "禅城区", "南海区", "顺德区", "三水区", "高明区"]:
        if region in data.get('商品住房成交数据', {}):
            for house_type in ["新建商品房", "存量房"]:
                if house_type in data['商品住房成交数据'][region]:
                    house_data = data['商品住房成交数据'][region][house_type]
                    rows += f"""
                    <tr>
                        <td><strong>{region}</strong></td>
                        <td>{house_type}</td>
                        <td>{house_data['套数']}</td>
                        <td>{house_data['面积']}</td>
                    </tr>
                    """

    footer = """
                </table>
            </div>

            <div class="footer">
                <h3>📎 附件说明</h3>
                <p>详细的Excel表格已作为附件发送，请查收！</p>
                <p>如有任何问题，请联系管理员。</p>
                <p><em>本邮件由智能监控机器人自动发送，请勿回复。</em></p>
            </div>
        </div>
    </body>
    </html>
    """

    html_content = html_template + rows + footer

    # 添加HTML正文
    msg.attach(MIMEText(html_content, 'html', 'utf-8'))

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

    # 发送邮件
    try:
        # 这里使用集成服务发送邮件
        # 先保存邮件内容到文件，供集成使用
        email_dir = "/workspace/projects/tmp/email"
        os.makedirs(email_dir, exist_ok=True)

        # 保存邮件信息
        email_info = {
            "recipient": recipient_email,
            "subject": msg['Subject'],
            "html_content": html_content,
            "attachment": excel_file
        }

        email_info_file = os.path.join(email_dir, "email_info.json")
        with open(email_info_file, 'w', encoding='utf-8') as f:
            json.dump(email_info, f, ensure_ascii=False, indent=2)

        print(f"✅ 邮件信息已准备就绪")
        print(f"📧 收件人: {recipient_email}")
        print(f"📎 附件: {excel_file}")
        print()
        print("=" * 80)
        print("📧 邮件内容预览:")
        print("=" * 80)
        print(f"主题: {msg['Subject']}")
        print(f"收件人: {recipient_email}")
        print(f"附件: 房产交易数据_{datetime.now().strftime('%Y%m%d')}.xlsx")
        print("=" * 80)

        return True

    except Exception as e:
        print(f"❌ 发送邮件失败: {e}")
        return False

if __name__ == "__main__":
    print("=" * 80)
    print("📧 正在准备发送邮件...")
    print("=" * 80)
    print()

    success = send_email_with_attachment()

    if success:
        print()
        print("=" * 80)
        print("✅ 邮件准备完成！")
        print()
        print("📬 下一步：使用邮件集成服务发送邮件")
        print("=" * 80)
    else:
        print()
        print("=" * 80)
        print("❌ 邮件准备失败")
        print("=" * 80)
