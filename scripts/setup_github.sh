#!/bin/bash
# GitHub Actions 自动监控配置脚本

echo "======================================"
echo "  🚀 配置离线自动监控系统"
echo "======================================"
echo ""

# 检查Git仓库
if [ ! -d ".git" ]; then
    echo "❌ 不是一个Git仓库"
    echo "请先在项目根目录运行: git init"
    exit 1
fi

echo "✅ Git仓库已初始化"
echo ""

# 检查GitHub Actions配置文件
if [ ! -f ".github/workflows/fangchan-monitor.yml" ]; then
    echo "❌ 找不到GitHub Actions配置文件"
    exit 1
fi

echo "✅ GitHub Actions配置文件已存在"
echo ""

# 检查脚本文件
if [ ! -f "scripts/simple_monitor.py" ] || [ ! -f "scripts/generate_excel.py" ]; then
    echo "❌ 监控脚本文件缺失"
    exit 1
fi

echo "✅ 监控脚本已就绪"
echo ""

# 提示用户输入GitHub仓库URL
echo "请输入您的GitHub仓库URL："
echo "格式: https://github.com/YOUR_USERNAME/YOUR_REPO.git"
echo ""
read -p "GitHub仓库URL: " GITHUB_REPO_URL

if [ -z "$GITHUB_REPO_URL" ]; then
    echo "❌ 仓库URL不能为空"
    exit 1
fi

echo ""
echo "正在配置..."
echo ""

# 添加远程仓库
if git remote get-url origin > /dev/null 2>&1; then
    echo "⚠️  已存在远程仓库，正在更新..."
    git remote set-url origin "$GITHUB_REPO_URL"
else
    echo "📡 添加远程仓库..."
    git remote add origin "$GITHUB_REPO_URL"
fi

echo "✅ 远程仓库已配置"
echo ""

# 提示用户推送代码
echo "======================================"
echo "  📤 下一步：推送代码到GitHub"
echo "======================================"
echo ""
echo "请运行以下命令推送代码："
echo ""
echo "  git push -u origin main"
echo ""
echo "或者如果您的默认分支是master："
echo ""
echo "  git branch -M master"
echo "  git push -u origin master"
echo ""
echo "推送完成后："
echo "1. 访问您的GitHub仓库"
echo "2. 点击 Settings → Actions → General"
echo "3. 启用 Allow all actions and reusable workflows"
echo "4. 点击 Actions 标签，选择工作流，点击 Run workflow 测试"
echo ""
echo "✅ 配置完成！"
