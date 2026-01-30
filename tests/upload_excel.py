#!/usr/bin/env python3
"""
上传Excel到对象存储并生成下载链接
"""
import os
from coze_coding_dev_sdk.s3 import S3SyncStorage
from datetime import datetime

def upload_to_s3():
    """上传Excel到对象存储"""
    excel_file = "/workspace/projects/tmp/房产交易数据_20260130.xlsx"

    if not os.path.exists(excel_file):
        print(f"❌ Excel文件不存在: {excel_file}")
        return None

    try:
        # 初始化对象存储
        storage = S3SyncStorage(
            endpoint_url=os.getenv("COZE_BUCKET_ENDPOINT_URL"),
            access_key="",
            secret_key="",
            bucket_name=os.getenv("COZE_BUCKET_NAME"),
            region="cn-beijing",
        )

        # 上传文件
        print(f"📤 正在上传文件到对象存储...")
        file_name = f"fangchan/fangchan_data_{datetime.now().strftime('%Y%m%d')}.xlsx"

        with open(excel_file, 'rb') as f:
            file_content = f.read()

        key = storage.upload_file(
            file_content=file_content,
            file_name=file_name,
            content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

        print(f"✅ 文件上传成功！")
        print(f"   对象Key: {key}")

        # 生成签名URL（有效时间7天）
        signed_url = storage.generate_presigned_url(
            key=key,
            expire_time=604800  # 7天 = 604800秒
        )

        print(f"\n📥 下载链接（7天内有效）：")
        print(f"   {signed_url}")
        print()

        return signed_url

    except Exception as e:
        print(f"❌ 上传失败: {str(e)}")
        return None

if __name__ == "__main__":
    print("=" * 80)
    print("📤 上传Excel到对象存储")
    print("=" * 80)
    print()

    url = upload_to_s3()

    if url:
        print("=" * 80)
        print("✅ 上传成功！")
        print()
        print("💡 你可以通过以下方式获取Excel文件：")
        print(f"   1. 点击上面的下载链接下载")
        print(f"   2. 复制链接到浏览器打开")
        print("=" * 80)
