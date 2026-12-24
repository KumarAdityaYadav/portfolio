import unittest

from tools.text_checks import problems


class TextCheckRegressions(unittest.TestCase):
    def test_empty_input(self):
        self.assertEqual(list(problems('')), [])

    def test_clean_lines(self):
        self.assertEqual(list(problems('first\nsecond\n')), [])

    def test_trailing_tab(self):
        self.assertIn((2, 'trailing whitespace'), list(problems('first\nsecond\t\n')))

    def test_missing_final_newline(self):
        self.assertIn((2, 'missing final newline'), list(problems('first\nsecond')))
