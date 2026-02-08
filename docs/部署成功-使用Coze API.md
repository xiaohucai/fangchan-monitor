# 🎉 部署成功 - 使用Coze API

## ✅ 部署结果

API信息：
- **请求方法**：POST
- **URL**：`https://7vffq2795v.coze.site/stream_run`
- **需要API Token**：是
- **Body params**：
  - `text`：输入的文本内容（string，必填）

---

## 🚀 下一步配置

### 第1步：获取API Token

请点击"管理 API Token"，然后：

1. **查看是否有已存在的API Token**
   - 如果有，告诉我Token是什么
   - 如果没有，点击"生成"或"创建"

2. **复制API Token**
   - 告诉我Token的值（或前几位）

---

### 第2步：配置EasyCron

获取API Token后，配置EasyCron：

**Cron任务配置：**
- **方法**：POST
- **URL**：`https://7vffq2795v.coze.site/stream_run`
- **Headers**：
  ```
  Authorization: Bearer YOUR_API_TOKEN
  ```
- **Body**：
  ```json
  {
    "text": "监控"
  }
  ```

---

## 📞 请告诉我

**点击"管理 API Token"后：**
1. 是否有已存在的API Token？
2. Token的值是什么？

---

**获取API Token后，立即配置EasyCron，实现每天早上9点自动监控！** 🎉
