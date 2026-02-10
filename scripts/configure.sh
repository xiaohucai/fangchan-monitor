#!/bin/bash
# 快速配置脚本 - 自动监控

set -e

echo "=========================================="
echo "🚀 佛山房产交易数据 - 离线自动监控配置"
echo "=========================================="
echo ""

# 步骤1：检查环境
echo "📋 步骤 1/5: 检查环境..."
echo ""

if [ ! -d "/workspace/projects" ]; then
    echo "❌ 项目目录不存在"
    exit 1
fi

cd /workspace/projects

# 步骤2：检查必需文件
echo "📋 步骤 2/5: 检查必需文件..."
echo ""

REQUIRED_FILES=(
    ".github/workflows/fangchan-monitor.yml"
    "scripts/simple_monitor.py"
    "scripts/generate_excel.py"
)

for file in "${REQUIRED_FILES[@]}"; do
    if [ -f "$file" ]; then
        echo "✅ $file"
    else
        echo "❌ 缺少文件: $file"
        exit 1
    fi
done

echo ""
echo "✅ 所有必需文件都存在"
echo ""

# 步骤3：检查Git仓库
echo "📋 步骤 3/5: 检查Git仓库..."
echo ""

if [ -d ".git" ]; then
    echo "✅ Git仓库已初始化"
else
    echo "🔧 初始化Git仓库..."
    git init
    echo "✅ Git仓库初始化完成"
fi

echo ""

# 步骤4：检查未提交的更改
echo "📋 步骤 4/5: 检查未提交的更改..."
echo ""

if git diff --quiet && git diff --cached --quiet; then
    echo "✅ 工作区干净，没有未提交的更改"
else
    echo "🔧 检测到未提交的更改，正在提交..."
    git add .
    git commit -m "feat: 添加离线自动监控功能" || echo "⚠️  没有新的更改需要提交"
    echo "✅ 更改已提交"
fi

echo ""

# 步骤5：检查远程仓库
echo "📋 步骤 5/5: 检查远程仓库..."
echo ""

if git remote get-url origin > /dev/null 2>&1; then
    REMOTE_URL=$(git remote get-url origin)
    echo "✅ 已配置远程仓库: $REMOTE_URL"
    echo ""
    echo "=========================================="
    echo "📤 推送代码到GitHub"
    echo "=========================================="
    echo ""
    echo "请运行以下命令："
    echo ""
    echo "  git push -u origin main"
    echo ""
    echo "（如果提示错误，尝试：git branch -M master && git push -u origin master）"
    echo ""
else
    echo "⚠️  未配置远程仓库"
    echo ""
    echo "=========================================="
    echo "🔧 配置远程仓库"
    echo "=========================================="
    echo ""
    echo "请先在GitHub上创建一个新仓库，然后运行："
    echo ""
    echo "  git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git"
    echo "  git push -u origin main"
    echo ""
    echo "（替换 YOUR_USERNAME 和 YOUR_REPO 为您的实际值）"
    echo ""
fi

echo ""
echo "=========================================="
echo "✅ 配置检查完成！"
echo "=========================================="
echo ""
echo "推送代码后的步骤："
echo ""
echo "1. 访问您的GitHub仓库"
echo "2. 点击 Settings → Actions → General"
echo "3. 找到 Actions permissions，选择："
echo "   ✅ Allow all actions and reusable workflows"
echo "4. 点击 Save"
echo ""
echo "5. 回到仓库主页，点击 Actions 标签"
echo "6. 选择 '佛山房产交易数据监控' 工作流"
echo "7. 点击 'Run workflow' → 'Run workflow' 进行测试"
echo ""
echo "测试成功后，系统将每天早上9点自动运行！"
echo ""
echo "📄 详细文档: docs/快速配置指南.md"
echo ""
