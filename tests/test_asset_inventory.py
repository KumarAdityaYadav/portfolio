import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from tools.asset_inventory import assets

class AssetTests(unittest.TestCase):
    def test_inventory(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "css").mkdir()
            (root / "css" / "style.css").write_bytes(b"abc")
            (root / "README.md").write_text("ignored")
            self.assertEqual(list(assets(root)), [("css/style.css", 3)])
