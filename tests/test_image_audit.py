import unittest
from tools.image_audit import ImageAudit

class ImageTests(unittest.TestCase):
    def test_missing_alt(self):
        audit = ImageAudit()
        audit.feed('<img src="a.png"><img src="b.png" alt=""><img src="c.png" alt="Chart">')
        self.assertEqual(audit.missing, [(1, "a.png")])
