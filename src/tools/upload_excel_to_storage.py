#!/usr/bin/env python3
"""
上传Excel文件到对象存储并生成下载链接
"""
import os
import json
from datetime import datetime
from coze_coding_dev_sdk.s3 import S3SyncStorage

def upload_excel_files():
    """上传tmp目录下的所有Excel文件到对象存储"""
    
    # 初始化对象存储客户端
    storage = S3SyncStorage(
        endpoint_url=os.getenv("COZE_BUCKET_ENDPOINT_URL"),
        access_key="",
        secret_key="",
        bucket_name=os.getenv("COZE_BUCKET_NAME"),
        region="cn-beijing",
    )
    
    # 获取tmp目录
    workspace_path = os.getenv("COZE_WORKSPACE_PATH", "/workspace/projects")
    tmp_dir = os.path.join(workspace_path, "tmp")
    
    # 查找所有Excel文件
    excel_files = []
    for filename in os.listdir(tmp_dir):
        if filename.endswith('.xlsx') and 'fangchan' in filename:
            file_path = os.path.join(tmp_dir, filename)
            excel_files.append((filename, file_path))
    
    if not excel_files:
        print("❌ 没有找到Excel文件")
        return []
    
    print(f"📊 找到 {len(excel_files)} 个Excel文件")
    print("=" * 60)
    
    results = []
    
    for filename, file_path in excel_files:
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
            
            results.append(result)
            print(f"🔗 下载链接: {download_url}")
            print()
            
        except Exception as e:
            print(f"❌ 上传失败 {filename}: {str(e)}")
            print()
            continue
    
    # 保存结果到JSON文件
    results_file = os.path.join(tmp_dir, "excel_download_links.json")
    with open(results_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    
    print("=" * 60)
    print(f"✅ 完成！共上传 {len(results)} 个文件")
    print(f"📁 下载链接已保存到: {results_file}")
    print()
    
    # 打印所有下载链接
    print("📋 所有下载链接：")
    print("-" * 60)
    for i, result in enumerate(results, 1):
        print(f"{i}. {result['文件名']}")
        print(f"   {result['下载链接']}")
        print()
    
    return results

if __name__ == "__main__":
    upload_excel_files()
