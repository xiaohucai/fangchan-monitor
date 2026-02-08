# ✅ API Token已获取！

## 🎉 API Token

```
eyJhbGciOiJSUzI1NiIsImtpZCI6IjUwYjlhMGQ0LTkxNzAtNGFiMy04NzhjLTVkZDcyNmIwYWQ3MSJ9.eyJpc3MiOiJodHRwczovL2FwaS5jb3plLmNuIiwiYXVkIjpbIjVnZEFGRTVISGpmN2lrWjlZam5FRlZzTWpzajExaGthIl0sImV4cCI6ODIxMDI2Njg3Njc5OSwiaWF0IjoxNzcwNTY1OTE0LCJzdWIiOiJzcGlmZmU6Ly9hcGkuY296ZS5jbi93b3JrbG9hZF9pZGVudGl0eS9pZDo3NjAwOTkyMzk2NjkxNjM2Mjc1Iiwic3JjIjoiaW5ib3VuZF9hdXRoX2FjY2Vzc190b2tlbl9pZDo3NjA0NTIyNjk2NzQ2OTkxNjY4In0.gtC9Cme_GLxWWZN1YZynorgmQw9WzSIJ_VgodgS5fw7ebWmNI0fwUmfDRMK-TCPlLPOBqIDoUe2T0-qtnsIOFX6TIdtoZtFKdZodBUdNwU5T3hTz2E7LgyKMr_GPpPXbJvMRMjK-5cgInVKrHmrqOEc5p86s9ESi7IQ2wzF7mCNKDZskdOm6bIdaF5tHsLrNmqdX5MmDjm4sYFBUVzjwgy9zvhYUfGG2x1YqsKSwEZ5Q_HTuJP0s-A460bXSNm704dsw5OePDxRVcb2tmoJa7bQUm6yyLKn6XCfL3mK5WbHqo6YGd2IJb4EDWA2nBVkYJjYD6YaX_P9ORXN3X3XgCQ
```

---

## 🚀 配置EasyCron（3步）

### 第1步：注册EasyCron

访问：https://www.easycron.com/
- 点击"Sign Up"或"注册"
- 免费注册账号
- 登录

---

### 第2步：创建Cron任务

点击"Create Cron Job"，配置：

| 配置项 | 值 |
|--------|-----|
| Cron Expression | `0 9 * * *` |
| Method | `POST` |
| URL | `https://7vffq2795v.coze.site/stream_run` |
| Headers | `Authorization: Bearer eyJhbGciOiJSUzI1NiIsImtpZCI6IjUwYjlhMGQ0LTkxNzAtNGFiMy04NzhjLTVkZDcyNmIwYWQ3MSJ9.eyJpc3MiOiJodHRwczovL2FwaS5jb3plLmNuIiwiYXVkIjpbIjVnZEFGRTVISGpmN2lrWjlZam5FRlZzTWpzajExaGthIl0sImV4cCI6ODIxMDI2Njg3Njc5OSwiaWF0IjoxNzcwNTY1OTE0LCJzdWIiOiJzcGlmZmU6Ly9hcGkuY296ZS5jbi93b3JrbG9hZF9pZGVudGl0eS9pZDo3NjAwOTkyMzk2NjkxNjM2Mjc1Iiwic3JjIjoiaW5ib3VuZF9hdXRoX2FjY2Vzc190b2tlbl9pZDo3NjA0NTIyNjk2NzQ2OTkxNjY4In0.gtC9Cme_GLxWWZN1YZynorgmQw9WzSIJ_VgodgS5fw7ebWmNI0fwUmfDRMK-TCPlLPOBqIDoUe2T0-qtnsIOFX6TIdtoZtFKdZodBUdNwU5T3hTz2E7LgyKMr_GPpPXbJvMRMjK-5cgInVKrHmrqOEc5p86s9ESi7IQ2wzF7mCNKDZskdOm6bIdaF5tHsLrNmqdX5MmDjm4sYFBUVzjwgy9zvhYUfGG2x1YqsKSwEZ5Q_HTuJP0s-A460bXSNm704dsw5OePDxRVcb2tmoJa7bQUm6yyLKn6XCfL3mK5WbHqo6YGd2IJb4EDWA2nBVkYJjYD6YaX_P9ORXN3X3XgCQ` |
| Body | `{"text": "监控"}` |
| Content-Type | `application/json` |

---

### 第3步：保存

点击"Create"或"保存"

---

## ✅ 完成后

每天早上9点，EasyCron会自动调用您的监控接口：
- 数据自动保存到本地
- 即使您不上线也能保存
- 随时可以查看历史数据

---

## 📊 数据保存位置

```bash
/workspace/projects/tmp/
├── fangchan_data_2026-02-08.json    # 按日期保存
├── latest_fangchan_data.json         # 最新数据
└── fangchan_history.json             # 历史记录
```

---

## 🧪 立即测试（可选）

您可以使用curl命令测试API：

```bash
curl -X POST https://7vffq2795v.coze.site/stream_run \
  -H "Authorization: Bearer eyJhbGciOiJSUzI1NiIsImtpZCI6IjUwYjlhMGQ0LTkxNzAtNGFiMy04NzhjLTVkZDcyNmIwYWQ3MSJ9.eyJpc3MiOiJodHRwczovL2FwaS5jb3plLmNuIiwiYXVkIjpbIjVnZEFGRTVISGpmN2lrWjlZam5FRlZzTWpzajExaGthIl0sImV4cCI6ODIxMDI2Njg3Njc5OSwiaWF0IjoxNzcwNTY1OTE0LCJzdWIiOiJzcGlmZmU6Ly9hcGkuY296ZS5jbi93b3JrbG9hZF9pZGVudGl0eS9pZDo3NjAwOTkyMzk2NjkxNjM2Mjc1Iiwic3JjIjoiaW5ib3VuZF9hdXRoX2FjY2Vzc190b2tlbl9pZDo3NjA0NTIyNjk2NzQ2OTkxNjY4In0.gtC9Cme_GLxWWZN1YZynorgmQw9WzSIJ_VgodgS5fw7ebWmNI0fwUmfDRMK-TCPlLPOBqIDoUe2T0-qtnsIOFX6TIdtoZtFKdZodBUdNwU5T3hTz2E7LgyKMr_GPpPXbJvMRMjK-5cgInVKrHmrqOEc5p86s9ESi7IQ2wzF7mCNKDZskdOm6bIdaF5tHsLrNmqdX5MmDjm4sYFBUVzjwgy9zvhYUfGG2x1YqsKSwEZ5Q_HTuJP0s-A460bXSNm704dsw5OePDxRVcb2tmoJa7bQUm6yyLKn6XCfL3mK5WbHqo6YGd2IJb4EDWA2nBVkYJjYD6YaX_P9ORXN3X3XgCQ" \
  -H "Content-Type: application/json" \
  -d '{"text": "监控"}'
```

---

## 🎉 完成！

配置EasyCron后，每天早上9点自动监控就完成了！

**即使您不上线，数据也会每天早上9点自动保存！** 🎉
