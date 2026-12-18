"""Проверки перемешивания массива."""

import unittest
from unittest.mock import call, patch

from calc.arrays import shuffle


class ShuffleTests(unittest.TestCase):
    def test_preserves_contents_and_returns_none(self):
        examples = ([], [7], [2, 2, 2], [2, 2, -1, 5])
        for original in examples:
            with self.subTest(original=original):
                values = original[:]
                self.assertIsNone(shuffle(values, seed=1))
                self.assertEqual(len(values), len(original))
                self.assertCountEqual(values, original)

    def test_same_seed(self):
        original = [12, 71, 35, 80, 61, 50, 87, 11, 20]
        first, second = original[:], original[:]
        shuffle(first, seed=42)
        shuffle(second, seed=42)
        self.assertEqual(first, second)

    def test_swaps_within_remaining_prefix(self):
        values = [0, 1, 2, 3]
        with patch("calc.arrays.random.Random") as generator:
            randint = generator.return_value.randint
            randint.side_effect = (1, 0, 1)
            shuffle(values, seed=4)
            generator.assert_called_once_with(4)
            self.assertEqual(randint.call_args_list, [call(0, 3), call(0, 2), call(0, 1)])
        self.assertEqual(values, [2, 3, 0, 1])
