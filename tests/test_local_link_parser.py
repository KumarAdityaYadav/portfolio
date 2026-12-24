import unittest
from tools.check_links import Links

class LocalLinkParserTests(unittest.TestCase):
    def test_empty_and_unrelated_attributes(self):
        parser = Links()
        parser.feed('<a href="" title="ignored">A</a><img src="icon.svg"><a href="about.html">B</a>')
        self.assertEqual(parser.links, ['icon.svg', 'about.html'])
