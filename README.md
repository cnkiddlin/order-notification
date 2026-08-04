# order-notification

订单催办通知服务，只提供后端接口，不包含 UI。

## 接口

### POST /api/reminders

入参（JSON）：

```json
{
  "order_id": "ORD-20260801-001",
  "handler": "王芳"
}
```

出参：

```json
{
  "success": true,
  "result": "ok",
  "order_id": "ORD-20260801-001",
  "handler": "王芳"
}
```

当前为模拟实现，收到合法请求后直接返回 `ok`。

### GET /healthz

健康检查接口，返回 `{"status": "ok"}`。

## 本地运行

```bash
pip install -r requirements.txt
python app.py
```

默认监听 `5556` 端口，可通过环境变量 `PORT` 修改。

## 构建与部署

`Dockerfile` 与 `openshift/` 目录下的配置参照 order-management 项目编写。
