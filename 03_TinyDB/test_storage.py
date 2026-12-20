from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from tinydb import TinyDB


class StorageTests(TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "test.tdb"
        self.db = TinyDB(self.path)

    def test_restart_and_compact(self):
        for i in range(100):
            self.db.put("ключ", str(i))
        db = TinyDB(self.path)
        self.assertEqual(db.get("ключ"), "99")
        before = self.path.stat().st_size
        db.compact()
        self.assertLess(self.path.stat().st_size, before)
        self.assertEqual(list(TinyDB(self.path).items()), [("ключ", "99")])
        self.assertTrue(db.check())

    def test_delete(self):
        self.assertFalse(self.db.delete("a"))
        self.db.put("a", "")
        self.assertEqual(self.db.get("a"), "")
        self.assertTrue(self.db.delete("a"))
        self.assertIsNone(TinyDB(self.path).get("a"))

    def test_corruption(self):
        self.db.put("key", "data")
        raw = self.path.read_bytes()
        for bad in [b"X" + raw[1:], raw[:-1], raw[:10]]:
            self.path.write_bytes(bad)
            with self.assertRaises(ValueError):
                TinyDB(self.path)
