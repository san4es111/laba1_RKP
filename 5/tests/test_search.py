"""Проверки двоичного поиска из предыдущих работ."""

import unittest

from calc.arrays import binary_search


class BinarySearchTests(unittest.TestCase):
    def test_first_index(self):
        self.assertEqual(binary_search([-3, 0, 5, 9], -3), 0)

    def test_duplicates(self):
        values = [-3, 0, 5, 5, 5, 9]
        index = binary_search(values, 5)
        self.assertIsNotNone(index)
        self.assertEqual(values[index], 5)

    def test_absent(self):
        self.assertIsNone(binary_search([-3, 0, 5, 9], 4))
        self.assertIsNone(binary_search([], 4))
