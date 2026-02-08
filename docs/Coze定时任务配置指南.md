# 🎯 Coze平台定时任务配置指南

## 📌 Coze定时任务配置位置

在Coze平台中，配置定时任务有以下几种方式：

---

## 🚀 方法一：使用Bot的自动化功能（推荐）

### 步骤：

1. **打开Bot配置**
   - 在Coze平台中，打开您的Bot
   - 点击"机器人"或"Bot"配置

2. **找到自动化/触发器**
   - 在Bot设置中，查找以下选项：
     - "自动化"（Automation）
     - "触发器"（Triggers）
     - "定时任务"（Scheduled Tasks）
     - "事件"（Events）

3. **添加定时触发**
   - 点击"添加触发器"或"新建自动化"
   - 选择"定时触发"（Time-based trigger）
   - 配置执行时间：每天 9:00

4. **配置执行动作**
   - 选择"调用Agent"或"运行脚本"
   - 输入执行命令：`python3 /workspace/projects/run_monitor.py`
   - 工作目录：`/workspace/projects`

5. **保存并启用**

---

## 🚀 方法二：使用工作流（Workflow）

### 步骤：

1. **创建工作流**
   - 在Coze中，点击"工作流"（Workflow）
   - 创建新的工作流
   - 命名为"佛山房产数据监控"

2. **配置工作流**
   - 添加一个"代码执行"或"脚本执行"节点
   - 输入脚本内容或调用路径：
     ```python
     import subprocess
     result = subprocess.run(
         ['python3', '/workspace/projects/run_monitor.py'],
         capture_output=True,
         text=True
     )
     return {"result": result.stdout, "status": result.returncode}
     ```

3. **配置定时触发**
   - 在工作流设置中，找到"定时触发"或"调度"
   - 设置执行时间：每天 9:00
   - 启用定时触发

---

## 🚀 方法三：使用API触发

如果Coze支持API触发：

1. **创建HTTP接口**
   - 创建一个简单的HTTP接口来触发监控
   - 接口地址：`/trigger-monitor`

2. **配置外部定时服务**
   - 使用EasyCron等服务定时调用该接口
   - 配置每天9点执行

---

## 🔍 查找Coze定时任务的具体位置

在Coze界面中，请查找以下位置：

### Bot配置页面
- 点击您的Bot
- 查找"设置"或"配置"
- 查找"自动化"、"触发器"、"定时任务"

### 工作流页面
- 点击"工作流"标签
- 创建或编辑工作流
- 查找"触发器"或"调度"设置

### 平台设置
- 查找"项目设置"
- 查找"自动化"或"定时任务"

---

## 💡 Coze定时任务关键词

在Coze中搜索这些关键词：
- **自动化**（Automation）
- **触发器**（Triggers）
- **定时任务**（Scheduled Tasks）
- **工作流**（Workflow）
- **事件**（Events）
- **调度**（Scheduler）

---

## 📋 配置参数

无论使用哪种方式，请使用以下配置：

| 参数 | 值 |
|------|-----|
| 任务名称 | 佛山房产交易数据每日监控 |
| 执行时间 | 每天 9:00 |
| Cron表达式 | `0 9 * * *` |
| 执行命令 | `python3 /workspace/projects/run_monitor.py` |
| 工作目录 | `/workspace/projects` |

---

## ✅ 验证配置

配置完成后，可以手动触发一次测试：

1. 在Coze中，找到您的Bot或工作流
2. 点击"测试"或"运行"
3. 检查执行结果
4. 查看日志：`tail -20 /workspace/projects/tmp/monitor.log`

---

## 📚 Coze官方文档

如果不确定具体位置，建议：
1. 查看Coze官方文档
2. 搜索"Coze 定时任务"或"Coze Automation"
3. 联系Coze客服支持

---

## 🎯 下一步

1. 在Coze中找到定时任务配置入口
2. 按照上述方法配置定时任务
3. 启用定时任务
4. 等待第二天早上9点自动执行

---

**如果还是找不到，请告诉我您在Coze中看到的主要菜单或按钮，我可以给您更具体的指导！**
