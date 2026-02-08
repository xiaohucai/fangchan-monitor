# 佛山房产交易数据监控系统

## 📊 项目简介

自动监控佛山房产交易网签数据，生成Excel报表并上传到对象存储。

**数据来源**：https://fsfc.fszj.foshan.gov.cn/

**监控范围**：
- 全市及五区（禅城、南海、顺德、三水、高明）
- 商品住房的新建商品房和存量房
- 成交套数和面积

---

## 🚀 快速开始

### 1. 手动执行监控

```bash
cd /workspace/projects
python3 run_monitor.py
```

### 2. 验证配置

```bash
cd /workspace/projects
python3 scripts/verify_scheduled_task.py
```

---

## ⏰ 定时监控

### 配置定时任务（Coze平台）

已创建配置文件：`config/scheduled-task.json`

**执行时间**：每天早上9:00
**Cron表达式**：`0 9 * * *`

#### 在Coze中配置

1. **打开您的Bot**
   - 在Coze主页，找到并点击您的Bot

2. **查找定时任务入口**
   - 查找"自动化"（Automation）⚙️
   - 或查找"触发器"（Triggers）
   - 或在工作流（Workflow）中配置

3. **添加定时任务**
   - 任务名称：`佛山房产交易数据每日监控`
   - 执行时间：每天 09:00
   - 执行命令：`python3 /workspace/projects/run_monitor.py`
   - 工作目录：`/workspace/projects`

4. **保存并启用**

详细配置指南请查看：
- [Coze定时任务快速配置](docs/Coze定时任务快速配置.md)
- [Coze定时任务配置指南](docs/Coze定时任务配置指南.md)

---

## 📁 项目结构

```
.
├── config/                       # 配置目录
│   ├── agent_llm_config.json    # Agent配置
│   └── scheduled-task.json      # 定时任务配置
├── docs/                         # 文档
│   ├── 使用说明.md              # 使用文档
│   ├── 定时监控配置指南.md      # 定时监控配置
│   ├── 平台定时触发配置指南.md  # 平台定时触发配置
│   ├── 自动化配置总结.md        # 自动化配置总结
│   ├── 定时触发配置完成.md      # 配置完成说明
│   └── 快速参考卡片.md          # 快速参考
├── scripts/                      # 脚本目录
│   ├── auto_monitor.py          # 核心监控脚本
│   ├── verify_scheduled_task.py # 验证脚本
│   └── ...
├── src/                          # 源码目录
│   ├── agents/                  # Agent代码
│   ├── tools/                   # 工具定义
│   └── storage/                 # 存储初始化
├── tmp/                          # 临时文件
│   ├── execution_records.json   # 执行记录
│   ├── monitor.log              # 执行日志
│   └── fangchan_data_*.xlsx     # Excel文件
├── run_monitor.py                # 监控执行入口
├── requirements.txt             # 依赖包
└── README.md                    # 本文件
```

---

## 📊 数据存储

### 本地存储
- **Excel文件**：`tmp/fangchan_data_YYYYMMDD.xlsx`
- **执行记录**：`tmp/execution_records.json`
- **执行日志**：`tmp/monitor.log`

### 对象存储
- **路径**：`fangchan/fangchan_data_YYYYMMDD_XXXXXX.xlsx`
- **下载链接**：每次执行后生成（7天有效）

---

## 🔍 查看结果

### 查看执行记录
```bash
cat /workspace/projects/tmp/execution_records.json
```

### 查看最新日志
```bash
tail -20 /workspace/projects/tmp/monitor.log
```

### 查看最新Excel文件
```bash
ls -lht /workspace/projects/tmp/*.xlsx | head -5
```

---

## 📚 文档

| 文档 | 说明 |
|------|------|
| [使用说明](docs/使用说明.md) | 详细的使用说明 |
| [定时监控配置指南](docs/定时监控配置指南.md) | 定时监控配置说明 |
| [平台定时触发配置指南](docs/平台定时触发配置指南.md) | 平台定时触发配置 |
| [自动化配置总结](docs/自动化配置总结.md) | 自动化配置总结 |
| [定时触发配置完成](docs/定时触发配置完成.md) | 配置完成说明 |
| [快速参考卡片](docs/快速参考卡片.md) | 快速参考 |

---

## ⚠️ 注意事项

1. **数据日期**：网站通常显示前一天的数据
2. **下载链接**：7天后过期，请及时下载
3. **网络要求**：确保网络连接稳定
4. **磁盘空间**：定期清理旧的Excel文件

---

## 🔧 故障排查

### 定时任务没有执行
1. 检查任务是否启用
2. 检查 Cron 表达式是否正确
3. 查看执行日志：`tail -50 /workspace/projects/tmp/monitor.log`

### 执行失败
1. 查看错误日志：`tail -50 /workspace/projects/tmp/monitor.log`
2. 检查网络连接：`ping fsfc.fszj.foshan.gov.cn`
3. 重新运行验证脚本：`python3 scripts/verify_scheduled_task.py`

---

## 📞 支持

如遇问题，请查看相关文档或查看执行日志定位问题。

---

**创建时间**：2026年2月8日
**状态**：✅ 运行正常，等待启用定时任务
