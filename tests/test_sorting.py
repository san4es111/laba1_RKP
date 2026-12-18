"""Общие проверки всех сортировок из предыдущих работ."""

import unittest

from calc.sorting import METHODS


class SortingTests(unittest.TestCase):
    def test_methods_in_both_directions(self):
        examples = (
            [-100, 4, 0, 4, -2, 100],
            [7],
            [-3, 0, 2, 7],
            [7, 2, 0, -3],
        )
        for name, sort in METHODS.items():
            for descending in (False, True):
                for original in examples:
                    with self.subTest(method=name, descending=descending, original=original):
                        values = original[:]
                        self.assertIsNone(sort(values, descending))
                        self.assertEqual(values, sorted(original, reverse=descending))
