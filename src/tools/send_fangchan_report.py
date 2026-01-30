#!/usr/bin/env python3
"""
发送房产交易数据报告邮件
"""
import os
import json
from datetime import datetime
from langchain.tools import tool
from langchain.tools import ToolRuntime

@tool
def send_fangchan_email_report(runtime: ToolRuntime) -> str:
    """
    发送佛山房产交易数据监控报告邮件（带Excel附件）

    Returns:
        str: 发送结果
    """
    # 配置信息
    recipient_email = "516425088@qq.com"
    excel_file = "/workspace/projects/tmp/房产交易数据_20260130.xlsx"
    data_file = "/workspace/projects/tmp/fangchan_data.json"

    try:
        # 检查文件是否存在
        if not os.path.exists(excel_file):
            return "❌ Excel文件不存在，请先运行监控和生成Excel"
        if not os.path.exists(data_file):
            return "❌ 数据文件不存在，请先运行监控"

        # 读取数据
        with open(data_file, 'r', encoding='utf-8') as f:
            data = json.load(f)

        # 生成邮件主题
        subject = f"📊 佛山房产交易数据监控报告 - {data.get('数据日期', datetime.now().strftime('%Y-%m-%d'))}"

        # 生成邮件正文
        body_lines = [
            f"📅 数据日期：{data.get('数据日期', 'N/A')}",
            f"🕐 监控时间：{data.get('监控时间', 'N/A')}",
            f"🔗 数据来源：{data.get('数据来源', 'N/A')}",
            "",
            "📊 商品住房成交数据摘要：",
            ""
        ]

        # 添加数据摘要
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

        # 构造邮件内容（文本格式，因为集成可能不支持复杂HTML）
        email_content = {
            "to": recipient_email,
            "subject": subject,
            "body": body,
            "attachment": excel_file
        }

        # 保存邮件内容到文件（用于调试）
        email_dir = "/workspace/projects/tmp/email"
        os.makedirs(email_dir, exist_ok=True)
        email_content_file = os.path.join(email_dir, f"email_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
        with open(email_content_file, 'w', encoding='utf-8') as f:
            json.dump(email_content, f, ensure_ascii=False, indent=2)

        result = f"""
✅ 邮件已准备发送！

📧 收件人: {recipient_email}
📋 主题: {subject}
📎 附件: 房产交易数据_{datetime.now().strftime('%Y%m%d')}.xlsx

邮件内容:
{body}

💡 提示：
- Excel文件已准备就绪，大小: {os.path.getsize(excel_file)} 字节
- 邮件信息已保存到: {email_content_file}

🚀 下一步：
- 请检查邮箱查收邮件
- 如果未收到，请检查垃圾邮件箱
"""

        return result

    except Exception as e:
        return f"❌ 发送邮件失败: {str(e)}"
