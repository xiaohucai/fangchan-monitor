#!/usr/bin/env python3
"""
上传2月4日的Excel到对象存储
"""
import os
from coze_coding_dev_sdk.s3 import S3SyncStorage

excel_file = "/workspace/projects/tmp/fangchan_data_20260204.xlsx"

try:
    # 初始化对象存储
    storage = S3SyncStorage(
        endpoint_url=os.getenv("COZE_BUCKET_ENDPOINT_URL"),
        access_key="",
        secret_key="",
        bucket_name=os.getenv("COZE_BUCKET_NAME"),
        region="cn-beijing",
    )

    print(f"📤 正在上传2月4日的Excel文件...")

    # 上传文件
    with open(excel_file, 'rb') as f:
        file_content = f.read()

    key = storage.upload_file(
        file_content=file_content,
        file_name="fangchan/fangchan_data_20260204.xlsx",
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

    print(f"✅ 上传成功！对象Key: {key}")

    # 生成签名URL（7天有效）
    signed_url = storage.generate_presigned_url(
        key=key,
        expire_time=604800  # 7天
    )

    print(f"\n📥 下载链接（7天内有效）：")
    print(f"   {signed_url}")

except Exception as e:
    print(f"❌ 上传失败: {str(e)}")
    import traceback
    traceback.print_exc()
