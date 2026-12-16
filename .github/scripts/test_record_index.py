import unittest

from record_index import render


class Index(unittest.TestCase):
    def test_order_and_optional_files(self):
        files = ["Records/OPS-002/README.md", "Records/CR-014/README.md",
                 "Records/CR-014/assets.md", "Records/CR-014/decisions.md"]
        report = render(files)
        self.assertEqual(report, render(reversed(files)))
        self.assertLess(report.index("CR-014"), report.index("OPS-002"))
        for path in files:
            self.assertIn(f"(../{path})", report)
        self.assertNotIn("OPS-002/assets.md", report)
        self.assertNotIn("OPS-002/decisions.md", report)
