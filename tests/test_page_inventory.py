import unittest
from tools.page_inventory import Metadata

class MetadataTests(unittest.TestCase):
    def test_title(self):
        parser = Metadata()
        parser.feed("<title>Portfolio &amp; Projects</title><p>Body</p>")
        self.assertEqual(parser.title, "Portfolio & Projects")

    def test_missing_title(self):
        parser = Metadata()
        parser.feed("<p>Body</p>")
        self.assertEqual(parser.title, "")
