import unittest
from tools.page_inventory import Metadata


class MetadataRegressions(unittest.TestCase):
    def test_entities(self):
        parser = Metadata()
        parser.feed('<title>Research &amp; Development</title>')
        self.assertEqual(parser.title, 'Research & Development')

    def test_body_excluded(self):
        parser = Metadata()
        parser.feed('<title>Portfolio</title><p>Other text</p>')
        self.assertEqual(parser.title, 'Portfolio')
