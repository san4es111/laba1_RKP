"""Проверки разбиения Ломуто и поиска порядковой статистики."""

import random
import unittest

from calc.selection import partition, statistic


class PartitionTests(unittest.TestCase):
    def test_partition_inside_list(self):
        original = [99, 2, 5, 2, -1, 7, -99]
        left, right = 1, 5
        for seed in (1, 2, 7):
            with self.subTest(seed=seed):
                values = original[:]
                position = partition(values, left, right, random.Random(seed))
                self.assertTrue(left <= position <= right)
                pivot = values[position]
                self.assertTrue(all(value <= pivot for value in values[left:position]))
                self.assertTrue(all(value > pivot for value in values[position + 1:right + 1]))
                self.assertEqual(values[:left], original[:left])
                self.assertEqual(values[right + 1:], original[right + 1:])
                self.assertCountEqual(values[left:right + 1], original[left:right + 1])


class StatisticTests(unittest.TestCase):
    def test_example_ranks(self):
        original = [12, 71, 35, 80, 61, 50, 87, 11, 20]
        for k, expected in ((1, 11), (4, 35), (9, 87)):
            with self.subTest(k=k):
                self.assertEqual(statistic(original[:], k, seed=1), expected)

    def test_single_value(self):
        self.assertEqual(statistic([-100], 1), -100)

    def test_duplicates(self):
        self.assertEqual(statistic([5, 2, 2, 9], 2, seed=1), 2)

    def test_all_ranks(self):
        examples = (
            [2, -1],
            [-5, -1, 0],
            [9, 3, 0, -4],
            [5, -1, 2, 2, 0],
            [3, 3, 3, 3, 3],
        )
        for original in examples:
            expected = sorted(original)
            for k, number in enumerate(expected, start=1):
                for seed in (0, 1, 42):
                    with self.subTest(original=original, k=k, seed=seed):
                        values = original[:]
                        self.assertEqual(statistic(values, k, seed), number)
                        self.assertEqual(sorted(values), expected)

    def test_empty_list(self):
        with self.assertRaises(ValueError):
            statistic([], 1)

    def test_invalid_ranks(self):
        for k in (0, -1, 4, 1.5, True, False):
            with self.subTest(k=k):
                with self.assertRaises(ValueError):
                    statistic([1, 2, 3], k)
