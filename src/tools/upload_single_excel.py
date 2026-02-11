#!/usr/bin/env python3
"""
上传指定Excel文件到对象存储
"""
import os
import json
from datetime import datetime
from coze_coding_dev_sdk.s3 import S3SyncStorage

def upload_single_excel(file_path):
    """上传单个Excel文件到对象存储"""
    
    # 初始化对象存储客户端
    storage = S3SyncStorage(
        endpoint_url=os.getenv("COZE_BUCKET_ENDPOINT_URL"),
        access_key="",
        secret_key="",
        bucket_name=os.getenv("COZE_BUCKET_NAME"),
        region="cn-beijing",
    )
    
    # 检查文件是否存在
    if not os.path.exists(file_path):
        print(f"❌ 文件不存在: {file_path}")
        return None
    
    filename = os.path.basename(file_path)
    
    try:
        # 上传文件
        print(f"📤 正在上传: {filename}")
        
        with open(file_path, 'rb') as f:
            file_key = storage.stream_upload_file(
                fileobj=f,
                file_name=filename,
                content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            )
        
        print(f"✅ 上传成功: {file_key}")
        
        # 生成下载链接（有效期7天）
        download_url = storage.generate_presigned_url(
            key=file_key,
            expire_time=7 * 24 * 60 * 60  # 7天
        )
        
        # 获取文件信息
        file_size = os.path.getsize(file_path)
        file_date = datetime.fromtimestamp(os.path.getmtime(file_path)).strftime("%Y-%m-%d")
        
        result = {
            "文件名": filename,
            "对象Key": file_key,
            "下载链接": download_url,
            "文件大小": f"{file_size / 1024:.1f} KB",
            "上传日期": file_date
        }
        
        print(f"🔗 下载链接: {download_url}")
        print()
        
        return result
        
    except Exception as e:
        print(f"❌ 上传失败 {filename}: {str(e)}")
        print()
        return None

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("用法: python3 upload_single_excel.py <文件路径>")
        sys.exit(1)
    
    file_path = sys.argv[1]
    result = upload_single_excel(file_path)
    
    if result:
        print("=" * 60)
        print("✅ 上传成功！")
        print(f"📊 文件名: {result['文件名']}")
        print(f"🔗 下载链接: {result['下载链接']}")
    else:
        print("❌ 上传失败")
