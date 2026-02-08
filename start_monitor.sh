#!/bin/bash
# 一键启动监控服务

echo "=========================================="
echo "🚀 启动佛山房产交易数据监控服务"
echo "=========================================="
echo ""

cd /workspace/projects

# 检查Python和依赖
echo "📦 检查依赖..."
python3 -c "import flask" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "⚠️  Flask未安装，正在安装..."
    pip install flask
fi

echo "✅ 依赖检查完成"
echo ""

# 启动服务
echo "⏰ 启动时间: $(date '+%Y-%m-%d %H:%M:%S')"
echo "🌐 接口地址: http://0.0.0.0:5001"
echo "📊 监控接口: http://0.0.0.0:5001/monitor"
echo ""
echo "💡 下一步："
echo "   1. 在Coze中获取公网访问地址"
echo "   2. 访问 https://www.easycron.com/ 配置定时任务"
echo "   3. 设置每天9点调用: http://YOUR_DOMAIN:5001/monitor"
echo ""
echo "=========================================="
echo ""

# 启动HTTP服务
python3 monitor_api.py
