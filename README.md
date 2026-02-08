# 佛山房产交易数据监控

## 🎯 自动监控方案

**每天早上9点自动监控并保存数据！**

---

## ✅ 当前状态

| 项目 | 状态 |
|------|------|
| 监控服务 | ✅ 已部署到Coze |
| 域名 | ✅ 已获取：`7vffq2795v.coze.site` |
| API接口 | ✅ 已生成：`https://7vffq2795v.coze.site/stream_run` |
| API Token | ⏳ 需要获取 |

---

## 📌 API信息

- **请求方法**：POST
- **URL**：`https://7vffq2795v.coze.site/stream_run`
- **需要API Token**：是
- **Body params**：
  - `text`：输入的文本内容（string，必填）

---

## 🚀 下一步操作

### 第1步：获取API Token

点击"管理 API Token"，查看或生成API Token，然后告诉我Token的值。

### 第2步：配置EasyCron

获取API Token后，配置EasyCron：

1. 访问：https://www.easycron.com/
2. 创建Cron任务：
   - **Cron Expression**：`0 9 * * *`
   - **Method**：POST
   - **URL**：`https://7vffq2795v.coze.site/stream_run`
   - **Headers**：`Authorization: Bearer YOUR_API_TOKEN`
   - **Body**：`{"text": "监控"}`

---

## 📞 请告诉我

**点击"管理 API Token"后：**
1. 是否有已存在的API Token？
2. Token的值是什么？

---

**获取API Token后，立即配置EasyCron，实现每天早上9点自动监控！** 🎉
