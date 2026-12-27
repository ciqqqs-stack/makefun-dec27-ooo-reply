import os
import tempfile
import unittest
from unittest import mock

import main


class TestEntry(unittest.TestCase):
    def test_entry_is_valid_single_line_within_limit(self):
        self.assertEqual(main.validate(main.ENTRY), main.ENTRY)
        self.assertGreaterEqual(len(main.ENTRY), 1)
        self.assertLessEqual(len(main.ENTRY), 200)
        self.assertNotIn("\n", main.ENTRY)

    def test_entry_is_one_sentence_out_of_office_reply(self):
        lowered = main.ENTRY.lower()
        for phrase in (
            "thanks for your email",
            "out of office",
            "new year's day",
            "auto-reply",
            "most productive thing i have done all year",
        ):
            self.assertIn(phrase, lowered)
        self.assertTrue(main.ENTRY.endswith("."))
        self.assertEqual(main.ENTRY.count("."), 1)

    def test_validate_rejects_multiline_and_overlong(self):
        with self.assertRaises(ValueError):
            main.validate("line one\nline two")
        with self.assertRaises(ValueError):
            main.validate("x" * 201)
        with self.assertRaises(ValueError):
            main.validate("")

    def test_write_entry_creates_entry_txt(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = main.write_entry(directory=tmp)
            self.assertEqual(os.path.basename(path), "entry.txt")
            with open(path, encoding="utf-8") as fh:
                content = fh.read()
            self.assertEqual(content.strip(), main.ENTRY)
            self.assertEqual(content.count("\n"), 1)

    def test_output_dir_env_override(self):
        with tempfile.TemporaryDirectory() as tmp:
            with mock.patch.dict(os.environ, {"MAKEFUN_OUTPUT_DIR": tmp}):
                self.assertEqual(main.output_dir(), tmp)
                path = main.write_entry()
                self.assertTrue(path.startswith(tmp))
                self.assertTrue(os.path.exists(path))


if __name__ == "__main__":
    unittest.main()
