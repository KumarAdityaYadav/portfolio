import unittest
from tools.text_checks import problems

class TextChecks(unittest.TestCase):
    def test_clean(self):
        self.assertEqual(list(problems("hello\n")), [])
    def test_trailing_space(self):
        self.assertEqual(list(problems("hello \n")), [(1, "trailing whitespace")])
    def test_final_newline(self):
        self.assertEqual(list(problems("hello")), [(1, "missing final newline")])
