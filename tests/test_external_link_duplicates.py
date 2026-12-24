import unittest
from tools.external_links import ExternalLinks

class ExternalLinkDuplicates(unittest.TestCase):
    def test_repeated_links(self):
        parser = ExternalLinks()
        parser.feed('<a href="https://example.com">A</a><a href="https://example.com">B</a>')
        self.assertEqual(parser.links, {'https://example.com'})
