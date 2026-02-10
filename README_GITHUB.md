# 佛山房产交易数据 - 离线自动监控系统

## 🎯 功能说明

这是一个**完全离线自动运行**的房产交易数据监控系统：

- ✅ 每天早上9点自动获取佛山房产交易数据
- ✅ 无需您保持在线
- ✅ 数据自动保存到GitHub仓库
- ✅ Excel报告自动生成
- ✅ 完全免费

---

## 🚀 快速配置（10分钟）

### 当前状态

⚠️  **需要配置GitHub远程仓库**

---

### 配置步骤

#### 1. 创建GitHub仓库（2分钟）

访问 https://github.com/new 创建新仓库

#### 2. 添加远程仓库（1分钟）

```bash
cd /workspace/projects

# 替换YOUR_USERNAME和YOUR_REPO为您的实际值
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
```

#### 3. 推送代码（2分钟）

```bash
git push -u origin main
```

#### 4. 启用GitHub Actions（2分钟）

1. 访问仓库的 **Settings** → **Actions** → **General**
2. 启用 **Allow all actions and reusable workflows**
3. 启用 **Read and write permissions**

#### 5. 测试运行（3分钟）

1. 访问仓库的 **Actions** 标签
2. 选择 **佛山房产交易数据监控**
3. 点击 **Run workflow**

---

## 📊 查看数据

### 在GitHub仓库中

```
your-repo/
└── data-archive/
    ├── fangchan_data_2026-02-10.json
    └── fangchan_data_20260210.xlsx
```

### 下载Excel

1. 进入 `data-archive/` 目录
2. 点击Excel文件
3. 点击 **Download**

---

## ⏰ 定时规则

- **运行时间**：每天早上9:00（北京时间）
- **运行平台**：GitHub Actions
- **数据来源**：https://fsfc.fszj.foshan.gov.cn/

---

## 📚 详细文档

- 📄 [配置步骤](docs/配置步骤.md) - 完整配置指南
- 📄 [快速配置指南](docs/快速配置指南.md) - 1分钟快速配置
- 📄 [GitHub Actions配置指南](docs/GitHub_Actions_配置指南.md) - 详细技术文档

---

## 🔧 命令参考

```bash
# 查看远程仓库
git remote -v

# 添加远程仓库
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git

# 推送代码
git push -u origin main

# 运行配置检查脚本
./scripts/configure.sh
```

---

## 🎉 配置完成后

从明天开始：
- ✅ 每天早上9点自动运行
- ✅ 无需您上线
- ✅ 数据自动保存
- ✅ Excel自动生成

---

## 📞 需要帮助？

查看详细文档：[docs/配置步骤.md](docs/配置步骤.md)
