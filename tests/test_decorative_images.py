import unittest
from tools.image_audit import ImageAudit

class DecorativeImages(unittest.TestCase):
    def test_empty_alt_is_allowed(self):
        audit = ImageAudit()
        audit.feed('<img src="decoration.svg" alt="">')
        self.assertEqual(audit.missing, [])
