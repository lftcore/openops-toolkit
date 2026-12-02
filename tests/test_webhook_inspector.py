
import unittest

from tools.webhook_inspector import inspect_payload


class TestWebhookInspector(unittest.TestCase):

    def test_valid_json_object(self):
        payload = '{"event": "order.created", "id": 123}'
        result = inspect_payload(payload)

        self.assertTrue(result["valid"])
        self.assertEqual(result["type"], "object")
        self.assertEqual(result["field_count"], 2)

    def test_valid_json_array(self):
        payload = '[1, 2, 3]'
        result = inspect_payload(payload)

        self.assertTrue(result["valid"])
        self.assertEqual(result["type"], "array")

    def test_valid_json_string(self):
        result = inspect_payload('"hello"')

        self.assertTrue(result["valid"])
        self.assertEqual(result["type"], "str")

    def test_empty_json_object(self):
        result = inspect_payload('{}')

        self.assertTrue(result["valid"])
        self.assertEqual(result["field_count"], 0)

    def test_invalid_json(self):
        payload = '{"event": "order.created"'

        with self.assertRaises(ValueError):
            inspect_payload(payload)


if __name__ == "__main__":
    unittest.main()
