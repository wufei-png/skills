import unittest

from page import page_size


class PageSizeTests(unittest.TestCase):
    def test_missing_limit_uses_default(self):
        self.assertEqual(page_size(None), 20)

    def test_zero_disables_output(self):
        self.assertEqual(page_size(0), 0)

    def test_explicit_limit_is_returned(self):
        self.assertEqual(page_size(8), 8)
