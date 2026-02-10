#!/bin/bash
# 启动监控服务的脚本

cd /workspace/projects

# 先停止可能存在的服务
pkill -f "python.*monitor_api.py" || true

# 启动服务（后台运行）
nohup python3 monitor_api.py > tmp/monitor_service.log 2>&1 &

echo "✅ 监控服务已启动"
echo "📊 访问地址: http://0.0.0.0:80/monitor"
echo "📋 日志文件: tmp/monitor_service.log"
