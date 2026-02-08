# 佛山房产交易数据监控

## 🎯 最简单的自动监控方案

**即使您不上线，数据也会每天早上9点自动保存！**

---

## 🚀 快速开始（3步）

### 1️⃣ 启动监控服务

```bash
cd /workspace/projects
./start_monitor.sh
```

或者：

```bash
python3 monitor_api.py
```

### 2️⃣ 获取公网访问地址

在Coze项目中，查看"公网访问地址"或"域名"

例如：`https://xxx.coze.cn`

### 3️⃣ 配置定时任务

1. 访问：https://www.easycron.com/（免费）
2. 创建Cron任务：
   - **Cron**: `0 9 * * *`
   - **URL**: `https://xxx.coze.cn:5001/monitor`
   - **Method**: GET
3. 完成！

---

## ✅ 完成！

以后每天早上9点，数据会自动保存到 `tmp/` 目录。

---

## 📊 查看数据

```bash
# 查看最新数据
cat tmp/latest_fangchan_data.json

# 查看历史数据
cat tmp/fangchan_history.json

# 查看所有数据文件
ls -lh tmp/fangchan_data_*.json
```

---

## 🌐 API接口

| 接口 | 说明 |
|------|------|
| `/monitor` | 执行监控并保存数据 |
| `/latest` | 获取最新数据 |
| `/history` | 获取历史数据 |
| `/health` | 健康检查 |

---

## 📚 详细文档

- [最简单方案使用说明](docs/最简单方案使用说明.md)
- [一键启动自动监控](docs/一键启动自动监控.md)

---

## 💡 常见问题

**Q: 需要每天手动操作吗？**
A: 不需要！配置一次后自动运行。

**Q: 即使我不上线也能保存吗？**
A: 是的！只要HTTP服务在运行，定时任务会自动执行。

**Q: 数据会丢失吗？**
A: 不会，数据保存在本地JSON文件中。

---

**就是这么简单！** 🎉
