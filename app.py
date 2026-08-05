import os

from flask import Flask, jsonify, request

app = Flask(__name__)


@app.route("/api/reminders", methods=["POST"])
def create_reminder():
    data = request.get_json(silent=True) or {}
    order_id = (data.get("order_id") or "").strip()
    handler = (data.get("handler") or "").strip()

    if not order_id or not handler:
        return jsonify({"success": False, "message": "订单编号和处理者不能为空"}), 400

    return jsonify(
        {
            "success": True,
            "result": "ok",
            "order_id": order_id,
            "handler": handler,
        }
    )


@app.route("/healthz")
def healthz():
    return jsonify({"status": "ok"})

@app.route("/")
def hello():
    return jsonify("Order Notification")


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8081"))
    app.run(debug=True, port=port)
