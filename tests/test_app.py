import os
import sys
import unittest


PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PROJECT_ROOT)

from app import app


class NotificationApiTestCase(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_create_reminder_returns_ok(self):
        response = self.client.post(
            "/api/reminders",
            json={"order_id": "ORD-20260801-001", "handler": "王芳"},
        )
        self.assertEqual(response.status_code, 200)
        payload = response.get_json()
        self.assertTrue(payload["success"])
        self.assertEqual(payload["result"], "ok")
        self.assertEqual(payload["order_id"], "ORD-20260801-001")
        self.assertEqual(payload["handler"], "王芳")

    def test_create_reminder_requires_fields(self):
        response = self.client.post(
            "/api/reminders",
            json={"order_id": "ORD-20260801-001"},
        )
        self.assertEqual(response.status_code, 400)
        self.assertFalse(response.get_json()["success"])

    def test_create_reminder_rejects_invalid_json(self):
        response = self.client.post(
            "/api/reminders",
            data="not-json",
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 400)
        self.assertFalse(response.get_json()["success"])

    def test_healthz(self):
        response = self.client.get("/healthz")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["status"], "ok")


if __name__ == "__main__":
    unittest.main()
