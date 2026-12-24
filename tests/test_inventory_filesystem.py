import tempfile
import unittest
from pathlib import Path
from tools.page_inventory import inventory


class InventoryFilesystemTests(unittest.TestCase):
    def test_sorted_html_files_only(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'z.html').write_text('<title> Last </title>', encoding='utf-8')
            (root / 'a.html').write_text('<title>First</title>', encoding='utf-8')
            (root / 'notes.txt').write_text('Ignored', encoding='utf-8')
            self.assertEqual(list(inventory(root)), [('a.html', 'First'), ('z.html', 'Last')])
