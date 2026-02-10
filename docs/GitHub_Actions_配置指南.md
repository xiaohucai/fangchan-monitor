# GitHub Actions 自动监控配置指南

## 🎯 方案说明

使用GitHub Actions实现**完全离线的自动监控**：
- ✅ 每天早上9点自动运行
- ✅ 无需您上线
- ✅ 数据自动保存到GitHub仓库
- ✅ Excel报告可随时下载
- ✅ 完全免费

---

## 📋 配置步骤

### 1️⃣ 将代码推送到GitHub仓库

```bash
# 初始化Git仓库（如果还没有）
git init
git add .
git commit -m "Initial commit"

# 关联GitHub仓库
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git

# 推送代码
git push -u origin main
```

> **注意**：将 `YOUR_USERNAME` 和 `YOUR_REPO` 替换为您自己的GitHub用户名和仓库名

---

### 2️⃣ 启用GitHub Actions

1. 打开您的GitHub仓库
2. 点击 **Settings**（设置）
3. 点击左侧的 **Actions**（工作流）
4. 确保 **Actions permissions** 设置为 **Allow all actions and reusable workflows**

---

### 3️⃣ 手动触发测试

1. 在GitHub仓库中，点击 **Actions** 标签页
2. 选择 **佛山房产交易数据监控** 工作流
3. 点击 **Run workflow**（运行工作流）
4. 选择分支（通常是 `main`）
5. 点击 **Run workflow**（绿色按钮）

---

### 4️⃣ 查看运行结果

1. 等待工作流运行完成（约1-2分钟）
2. 点击运行记录查看详情
3. 成功后，您会看到：
   - ✅ 监控数据已获取
   - ✅ Excel报告已生成
   - ✅ 数据已提交到仓库

---

## 📁 数据存储位置

### 在GitHub仓库中

数据会保存在仓库的 `data-archive/` 目录下：

```
your-repo/
└── data-archive/
    ├── fangchan_data_2026-02-08.json
    ├── fangchan_data_2026-02-09.json
    ├── fangchan_data_2026-02-10.json
    └── fangchan_data_20260210.xlsx
```

### 下载Excel报告

**方法1：直接下载**
1. 在仓库中找到 `data-archive/` 目录
2. 点击Excel文件
3. 点击 **Download** 下载

**方法2：从Actions下载**
1. 点击仓库的 **Actions** 标签页
2. 选择一次运行记录
3. 滚动到底部的 **Artifacts** 部分
4. 下载Excel文件（保留90天）

---

## ⏰ 定时规则

工作流配置为：
- **北京时间**：每天早上9:00
- **UTC时间**：每天凌晨1:00
- **时区转换**：`cron: '0 1 * * *'`

如需修改时间，编辑 `.github/workflows/fangchan-monitor.yml` 文件。

---

## 🔧 高级配置

### 修改运行时间

编辑 `.github/workflows/fangchan-monitor.yml`：

```yaml
on:
  schedule:
    # 改为每天早上8点运行（UTC时间0点）
    - cron: '0 0 * * *'
```

### 修改监控频率

```yaml
# 每小时运行一次
- cron: '0 * * * *'

# 每天运行两次（早上9点和下午5点）
- cron: '0 1,9 * * *'
```

---

## 📊 查看历史数据

1. 访问仓库的 `data-archive/` 目录
2. 查看所有历史数据文件
3. 每天的数据都有独立的JSON文件

---

## 🚨 故障排查

### 工作流运行失败

1. 点击失败的工作流记录
2. 查看错误日志
3. 常见问题：
   - 网站无法访问（网站维护）
   - 数据结构变化（网站改版）

### 没有生成Excel文件

检查 `scripts/generate_excel.py` 是否存在，并且有执行权限。

---

## 💡 使用技巧

### 手动触发监控

除了定时运行，您还可以随时手动触发：

1. 访问仓库的 **Actions** 页面
2. 选择 **佛山房产交易数据监控**
3. 点击 **Run workflow**

### 通知功能（可选）

如果需要在监控完成后收到通知，可以在工作流中添加：

```yaml
- name: 发送通知
  uses: actions/github-script@v7
  with:
    script: |
      github.rest.issues.create({
        owner: context.repo.owner,
        repo: context.repo.repo,
        title: `房产数据监控 ${context.runNumber}`,
        body: '数据已更新，请查看 data-archive 目录'
      })
```

---

## ✅ 验证配置

### 检查1：工作流文件存在

确认 `.github/workflows/fangchan-monitor.yml` 文件存在

### 检查2：脚本文件存在

确认以下文件存在：
- `scripts/simple_monitor.py`
- `scripts/generate_excel.py`

### 检查3：手动运行成功

点击 **Run workflow** 手动触发一次，确认成功

---

## 🎉 完成！

配置完成后：
- ✅ 每天早上9点自动监控
- ✅ 无需您上线
- ✅ 数据自动保存
- ✅ Excel自动生成

---

## 📞 需要帮助？

如果遇到问题，请提供：
1. GitHub Actions运行日志
2. 错误信息
3. 工作流配置文件内容
