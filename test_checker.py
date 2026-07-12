import unittest
from checker import validate


CONTRACT = {"columns": {"id": {"required": True, "unique": True}, "age": {"type": "integer", "min": 0}}}


class CheckerTests(unittest.TestCase):
    def test_accepts_valid_rows(self):
        self.assertTrue(validate([{ "id": "1", "age": "20" }], CONTRACT)["valid"])

    def test_rejects_bad_integer_range(self):
        report = validate([{ "id": "1", "age": "-1" }], CONTRACT)
        self.assertEqual(report["errors"][0]["kind"], "min")

    def test_rejects_duplicate_identifier(self):
        report = validate([{ "id": "1", "age": "20" }, { "id": "1", "age": "21" }], CONTRACT)
        self.assertEqual(report["errors"][0]["kind"], "duplicate")


if __name__ == "__main__":
    unittest.main()
