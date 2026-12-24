import unittest
from tools.external_links import ExternalLinks

class ExternalLinkTests(unittest.TestCase):
    def test_links(self):
        parser = ExternalLinks()
        parser.feed('<a href="https://example.com">A</a><a href="https://example.com">B</a><a href="index.html">C</a>')
        self.assertEqual(parser.links, {"https://example.com"})
