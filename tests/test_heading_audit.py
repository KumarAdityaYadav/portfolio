import unittest
from tools.heading_audit import HeadingAudit

class HeadingTests(unittest.TestCase):
    def test_skipped_level(self):
        audit = HeadingAudit()
        audit.feed("<h1>Title</h1><h3>Section</h3>")
        self.assertEqual(audit.skips, [(1, 3)])
    def test_valid_order(self):
        audit = HeadingAudit()
        audit.feed("<h1>A</h1><h2>B</h2><h3>C</h3><h2>D</h2>")
        self.assertEqual(audit.skips, [])
