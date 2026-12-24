import os
import sys
import tempfile
import unittest
from decimal import Decimal

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import main


class EntryTests(unittest.TestCase):
    def test_exact_entry_and_length(self):
        self.assertTrue(
            main.ENTRY.startswith(
                "Santal 33-inspired eau de parfum (not the original)"
            )
        )
        self.assertEqual(len(main.ENTRY), 909)
        self.assertLessEqual(len(main.ENTRY), 1000)
        self.assertEqual(main.validate_entry(main.ENTRY), main.ENTRY)

    def test_grams_add_up_exactly(self):
        top = main._line_grams(main.ENTRY, "Top:")
        heart = main._line_grams(main.ENTRY, "Heart:")
        base = main._line_grams(main.ENTRY, "Base:")
        self.assertEqual(top, Decimal("0.35"))
        self.assertEqual(heart, Decimal("0.75"))
        self.assertEqual(base, Decimal("3.40"))
        self.assertEqual(top + heart + base, Decimal("4.50"))
        self.assertEqual(Decimal("4.50") + Decimal("25.50"), Decimal("30.00"))
        self.assertEqual(Decimal("4.50") / Decimal("30.00"), Decimal("0.15"))

    def test_rejects_tampered_or_incomplete_formulas(self):
        bad_entries = [
            "",
            "   ",
            main.ENTRY.replace("sandalwood oil 1.60g", "sandalwood oil 1.70g"),
            main.ENTRY.replace("cardamom oil 0.30g", "cardamom oil 0.20g"),
            main.ENTRY.replace("patch-test", "try it"),
            main.ENTRY.replace("macerate", "wait"),
            main.ENTRY.replace("not the original", "the real thing"),
            main.ENTRY.replace("Heart:", "Middle:"),
            main.ENTRY + "x" * 200,  # over the 1000-character gate
            " " + main.ENTRY,
        ]
        for bad in bad_entries:
            with self.subTest(bad=bad[:60]):
                with self.assertRaises(ValueError):
                    main.validate_entry(bad)

    def test_structure_lines_and_utf8_bytes(self):
        lines = main.ENTRY.splitlines()
        self.assertEqual(len(lines), 7)
        self.assertTrue(lines[1].startswith("Top: cardamom oil"))
        self.assertTrue(lines[2].startswith("Heart: orris"))
        self.assertTrue(lines[3].startswith("Base: sandalwood oil"))
        self.assertIn("4 weeks", lines[5])
        self.assertIn("patch-test", lines[6])
        # Two em dashes are the only non-ASCII characters: 909 chars
        # encode to 913 UTF-8 bytes, still one exact pinned size.
        self.assertEqual(len(main.ENTRY.encode("utf-8")), 913)

    def test_write_and_readback_round_trip(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "nested", "entry.txt")
            self.assertEqual(main.write_entry(path), main.ENTRY)
            with open(path, "rb") as handle:
                raw = handle.read()
            self.assertEqual(raw, main.ENTRY.encode("utf-8"))
            self.assertFalse(raw.endswith(b"\n"))


if __name__ == "__main__":
    unittest.main()
