import unittest
import app as a


class Tests(unittest.TestCase):
    def test_sources(self):
        self.assertIn("pipeline.md:2:", a.answer("rollback", a.chunks("notes")))

    def test_abstention(self):
        self.assertEqual(a.answer("absent", [("a","text")]), "No matching evidence.")

    def test_local_generation(self):
        import io
        from unittest.mock import patch
        with patch("app.urlopen", return_value=io.BytesIO(b'{"response":"draft"}')):
            self.assertIn("[a] test", a.answer("test", [("a","test")], "local"))
