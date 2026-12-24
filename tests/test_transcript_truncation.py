import re
import unittest

from pawbench.grader import MAX_TEXT_EVENT_CHARS, _truncate_middle


class TranscriptTruncationTest(unittest.TestCase):
    def test_marker_counts_every_omitted_character(self):
        for limit, length in ((MAX_TEXT_EVENT_CHARS, MAX_TEXT_EVENT_CHARS + 1), (100, 190)):
            with self.subTest(limit=limit):
                text = "A" + "x" * (length - 2) + "Z"
                result = _truncate_middle(text, limit)
                head, count, tail = re.split(r"\n\n\.\.\.\[truncated (\d+) chars\]\.\.\.\n\n", result)
                self.assertEqual(len(result), limit)
                self.assertEqual(int(count), length - len(head) - len(tail))
                self.assertTrue(head.startswith("A"))
                self.assertTrue(tail.endswith("Z"))

    def test_budget_smaller_than_marker(self):
        text = "abcdefghij"
        self.assertEqual(_truncate_middle(text, 4), "abij")
        self.assertEqual(_truncate_middle(text, 0), text)
