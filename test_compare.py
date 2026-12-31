import unittest
from compare import review


class ScopeTests(unittest.TestCase):
    def test_unexpected(self):
        self.assertEqual(review(104, 104, "29", "29,31")["unexpected"], [31])

    def test_missing(self):
        self.assertEqual(review(104, 104, "29", "none")["missing"], [29])

    def test_changed_count(self):
        self.assertTrue(review(104, 106, "29", "29")["hold"])

    def test_exact(self):
        self.assertFalse(review(20, 20, "19,2", "2,19")["hold"])

    def test_no_changes(self):
        self.assertFalse(review(10, 10, "none", "none")["hold"])

    def test_range(self):
        with self.assertRaises(ValueError):
            review(20, 20, "0", "1")
