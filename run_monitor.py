#!/usr/bin/env python3
"""
佛山房产交易数据监控API
可被外部定时任务或Webhook调用
"""
import sys
import os
sys.path.insert(0, '/workspace/projects')

from scripts.auto_monitor import monitor_data, generate_excel, upload_to_storage, display_summary
from datetime import datetime
import json

def main():
    """主函数 - 执行监控"""
    print("=" * 80)
    print(f"🚀 佛山房产交易数据自动监控 - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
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

        # 6. 保存执行记录
        record = {
            "执行时间": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "数据日期": data.get("数据日期"),
            "状态": "成功",
            "下载链接": download_url if download_url else "无"
        }

        record_file = "/workspace/projects/tmp/execution_records.json"
        try:
            if os.path.exists(record_file):
                with open(record_file, 'r', encoding='utf-8') as f:
                    records = json.load(f)
            else:
                records = []

            records.append(record)

            with open(record_file, 'w', encoding='utf-8') as f:
                json.dump(records, f, ensure_ascii=False, indent=2)

        except Exception as e:
            print(f"⚠️  保存执行记录失败: {e}")

        # 7. 返回成功状态
        print("✅ 任务执行成功")
        return 0

    except Exception as e:
        print(f"❌ 任务执行失败: {str(e)}")
        import traceback
        traceback.print_exc()
        return 1

if __name__ == "__main__":
    sys.exit(main())
