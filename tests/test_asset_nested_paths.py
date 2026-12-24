import tempfile
import unittest
from pathlib import Path
from tools.asset_inventory import assets

class NestedAssets(unittest.TestCase):
    def test_nested_binary_asset(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            folder = root / 'assets' / 'icons'
            folder.mkdir(parents=True)
            (folder / 'icon.bin').write_bytes(b'abc')
            self.assertEqual(list(assets(root)), [('assets/icons/icon.bin', 3)])
