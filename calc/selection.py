"""Поиск порядковой статистики разбиением Ломуто."""

import random


def partition(values, left, right, rng):
    """Разбивает участок с включёнными границами и возвращает индекс опорного."""
    pivot_index = rng.randint(left, right)
    values[pivot_index], values[right] = values[right], values[pivot_index]
    pivot = values[right]
    position = left

    for index in range(left, right):
        if values[index] <= pivot:
            values[position], values[index] = values[index], values[position]
            position += 1

    values[position], values[right] = values[right], values[position]
    return position


def statistic(values, k, seed=None):
    """Возвращает k-е наименьшее значение, переставляя элементы списка."""
    if not values:
        raise ValueError("массив пуст")
    if not isinstance(k, int) or isinstance(k, bool) or not 1 <= k <= len(values):
        raise ValueError(f"номер статистики должен быть целым числом от 1 до {len(values)}")

    rng = random.Random(seed)
    target = k - 1
    left, right = 0, len(values) - 1
    while left < right:
        position = partition(values, left, right, rng)
        if target == position:
            return values[position]
        if target < position:
            right = position - 1
        else:
            left = position + 1

    return values[left]
