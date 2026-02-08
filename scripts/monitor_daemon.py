#!/usr/bin/env python3
"""
后台监控脚本 - 每天早上9点自动监控
"""
import time
import subprocess
from datetime import datetime

print("=" * 80)
print("🚀 佛山房产交易数据后台监控服务")
print("=" * 80)
print()
print("✅ 服务已启动")
print("⏰ 将在每天早上9点自动监控")
print()

# 创建日志文件
log_file = "/workspace/projects/tmp/monitor_service.log"

try:
    while True:
        # 获取当前时间
        now = datetime.now()
        current_hour = now.hour
        current_minute = now.minute

        print(f"⏰ {now.strftime('%Y-%m-%d %H:%M:%S')} - 运行中...", flush=True)

        # 检查是否是早上9点
        if current_hour == 9 and current_minute == 0:
            print("=" * 80, flush=True)
            print(f"🕘 {now.strftime('%Y-%m-%d %H:%M:%S')} - 执行每日监控", flush=True)
            print("=" * 80, flush=True)

            # 运行监控脚本
            try:
                result = subprocess.run(
                    ['/usr/bin/python3', '/workspace/projects/scripts/auto_monitor.py'],
                    capture_output=True,
                    text=True,
                    timeout=300
                )

                # 写入日志
                with open(log_file, 'a', encoding='utf-8') as f:
                    f.write(f"\n{'=' * 80}\n")
                    f.write(f"监控时间: {now.strftime('%Y-%m-%d %H:%M:%S')}\n")
                    f.write(f"{'=' * 80}\n")
                    f.write(result.stdout)
                    if result.stderr:
                        f.write(f"错误:\n{result.stderr}\n")

                print("✅ 监控完成", flush=True)

            except subprocess.TimeoutExpired:
                print("❌ 监控超时", flush=True)
            except Exception as e:
                print(f"❌ 监控失败: {e}", flush=True)

        # 每分钟检查一次
        time.sleep(60)

except KeyboardInterrupt:
    print("\n⚠️  服务已停止")
except Exception as e:
    print(f"\n❌ 服务异常: {e}")
