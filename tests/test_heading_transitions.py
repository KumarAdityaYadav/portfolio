import unittest
from tools.heading_audit import HeadingAudit

class HeadingTransitions(unittest.TestCase):
    def test_return_to_parent(self):
        audit = HeadingAudit()
        audit.feed('<h1>A</h1><h2>B</h2><h3>C</h3><h2>D</h2>')
        self.assertEqual(audit.skips, [])
