#!/usr/bin/env python3
"""
检查对象存储中是否有历史数据
"""
from coze_coding_dev_sdk.s3 import S3SyncStorage
import os

try:
    # 初始化对象存储
    storage = S3SyncStorage(
        endpoint_url=os.getenv("COZE_BUCKET_ENDPOINT_URL"),
        access_key="",
        secret_key="",
        bucket_name=os.getenv("COZE_BUCKET_NAME"),
        region="cn-beijing",
    )

    print("=" * 80)
    print("🔍 检查云端对象存储中的历史数据")
    print("=" * 80)
    print()

    # 列出所有fangchan相关的文件
    result = storage.list_files(prefix="fangchan/", max_keys=100)

    print(f"找到 {len(result['keys'])} 个文件:")
    print()

    for key in result['keys']:
        print(f"  • {key}")

    print()
    print("=" * 80)

except Exception as e:
    print(f"❌ 查询失败: {str(e)}")
    import traceback
    traceback.print_exc()
