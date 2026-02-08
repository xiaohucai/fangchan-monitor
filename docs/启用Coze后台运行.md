# 🚀 启用Coze后台运行

## 📌 在Coze中启用后台运行

### 步骤：

1. **打开项目设置**
   - 在Coze中，找到您的项目
   - 点击"设置"或"配置"

2. **找到后台运行选项**
   - 查找以下选项之一：
     - "后台运行"（Background Run）
     - "持续运行"（Persistent）
     - "守护进程"（Daemon）
     - "自动重启"（Auto Restart）

3. **启用后台运行**
   - 勾选"启用"或"Active"
   - 保存配置

4. **确认服务配置**
   - 确保启动命令为：`python3 /workspace/projects/monitor_api.py`
   - 确保端口为：5001

---

## ✅ 启用后

服务将会：
- ✅ 对话结束后继续运行
- ✅ 自动重启（如果崩溃）
- ✅ 持续接收定时请求
- ✅ 每天早上9点自动保存数据

---

## 🎯 下一步：配置EasyCron

后台运行启用后，配置EasyCron：

1. 访问：https://www.easycron.com/
2. 创建Cron任务：
   - **Cron表达式**：`0 9 * * *`
   - **URL**：`http://YOUR_DOMAIN:5001/monitor`
   - **Method**：GET
3. 完成！

---

**启用后台运行后，即使您不上线，数据也会每天早上9点自动保存！**
