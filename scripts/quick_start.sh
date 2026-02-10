#!/bin/bash
# 快速启动脚本 - 一键配置

echo "=========================================="
echo "🚀 佛山房产交易数据 - 一键配置"
echo "=========================================="
echo ""

# 检查是否已配置远程仓库
if git remote get-url origin > /dev/null 2>&1; then
    echo "✅ 已配置远程仓库"
    echo ""
    echo "📤 推送代码到GitHub..."
    echo ""
    git push -u origin main
    echo ""
    echo "✅ 代码已推送！"
    echo ""
    echo "下一步："
    echo "1. 访问您的GitHub仓库"
    echo "2. 启用GitHub Actions"
    echo "3. 测试运行"
    echo ""
    echo "📄 详细说明: docs/配置步骤.md"
else
    echo "⚠️  未配置远程仓库"
    echo ""
    echo "请先配置GitHub仓库："
    echo ""
    echo "1. 访问 https://github.com/new 创建新仓库"
    echo ""
    echo "2. 添加远程仓库（替换YOUR_USERNAME和YOUR_REPO）："
    echo "   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git"
    echo ""
    echo "3. 推送代码："
    echo "   git push -u origin main"
    echo ""
    echo "4. 启用GitHub Actions："
    echo "   - 访问仓库的 Settings → Actions → General"
    echo "   - 启用 'Allow all actions and reusable workflows'"
    echo "   - 启用 'Read and write permissions'"
    echo ""
    echo "5. 测试运行："
    echo "   - 访问仓库的 Actions 标签"
    echo "   - 点击 'Run workflow'"
    echo ""
    echo "📄 详细说明: docs/配置步骤.md"
fi
