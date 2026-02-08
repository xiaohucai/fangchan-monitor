# 佛山房产交易数据监控

## 🎯 自动监控方案

**每天早上9点自动监控并保存数据！**

---

## ✅ 当前状态

| 项目 | 状态 |
|------|------|
| 监控服务 | ✅ 正在运行（端口5001） |
| 域名 | ✅ 已获取：`7vffq2795v.coze.site` |
| 端口映射 | ⏳ 需要在Coze"部署"中配置 |
| EasyCron | ⏳ 配置端口映射后进行 |

---

## ⚠️ 当前问题

访问 `http://7vffq2795v.coze.site/monitor` 返回401错误（需要授权）

---

## 🔍 下一步操作

### 第1步：配置访问权限

在"部署"设置中，点击"更多配置"，查找：

- 访问控制（Access Control）
- 访问权限（Access Permissions）
- 公共访问（Public Access）

配置为允许公共访问。

### 第2步：配置EasyCron

配置访问权限后，配置EasyCron：

1. 访问：https://www.easycron.com/
2. 创建Cron任务：
   - **Cron Expression**：`0 9 * * *`
   - **URL**：`http://7vffq2795v.coze.site/monitor`
   - **Method**：GET

---

### 第2步：配置EasyCron

端口映射配置完成后：

1. 访问：https://www.easycron.com/
2. 创建Cron任务：
   - **Cron Expression**：`0 9 * * *`
   - **URL**：`http://7vffq2795v.coze.site/monitor`
   - **Method**：GET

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

- [域名访问配置](docs/域名访问配置.md)
- [当前状态总结](docs/当前状态总结.md)
- [配置EasyCron](docs/配置EasyCron.md)

---

## 💡 请告诉我

**在"部署"设置中，您看到了哪些与网络、端口、路由相关的选项？**

例如：
- 端口配置
- 端口映射
- 路由规则

我会根据您看到的选项，帮您配置正确的访问方式！

---

**配置端口映射后，就可以使用EasyCron自动监控了！** 🎉
