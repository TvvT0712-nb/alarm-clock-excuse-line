import os
import tempfile
import unittest

import main


class TestAlarmExcuse(unittest.TestCase):
    def test_winner_is_one_line(self):
        line = main.choose()
        self.assertNotIn("\n", line)
        self.assertTrue(line.endswith("."))

    def test_winner_is_alarm_voice(self):
        self.assertTrue(main.choose().startswith("I "))

    def test_all_candidates_scored(self):
        for line, scores in main.CANDIDATES:
            self.assertEqual(len(scores), 5)
            self.assertTrue(all(1 <= s <= 5 for s in scores))

    def test_main_writes_entry(self):
        with tempfile.TemporaryDirectory() as td:
            out = os.path.join(td, "entry.txt")
            os.environ["ENTRY_OUT"] = out
            try:
                main.main()
            finally:
                del os.environ["ENTRY_OUT"]
            self.assertEqual(open(out).read().strip(), main.choose())


if __name__ == "__main__":
    unittest.main()
