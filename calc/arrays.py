"""Генерация, проверка и поиск элементов целочисленного массива."""
import random

MAX_VALUE = 1_000_000
MIN_VALUE = MAX_VALUE*(-1)

MAX_COUNT = 1_000_000
MAX_SEARCH = 1000


def validate_count(count):
    """Проверяет допустимое число элементов."""
    if not 1 <= count <= MAX_COUNT:
        raise ValueError(f"количество элементов вне диапазона 1..{MAX_COUNT}")


def fill(count, low=MIN_VALUE, high=MAX_VALUE, seed=None):
    """Создаёт массив с равновероятными значениями от low до high включительно."""
    validate_count(count)
    if not MIN_VALUE <= low <= high <= MAX_VALUE:
        raise ValueError(f"требуется {MIN_VALUE} <= min <= max <= {MAX_VALUE}")
    generator = random.Random(seed)
    return [generator.randint(low, high) for _ in range(count)]


def binary_search(values, target):
    """Ищет значение в возрастающем массиве, возвращает индекс или None."""
    left, right = 0, len(values) - 1
    while left <= right:
        middle = (left + right) // 2
        if values[middle] == target:
            return middle
        # Оставляем только половину, которая может содержать target.
        if values[middle] < target:
            left = middle + 1
        else:
            right = middle - 1
    return None


def shuffle(values, seed=None):
    """Перемешивает список на месте алгоритмом Фишера–Йетса."""
    rng = random.Random(seed)
    for index in range(len(values) - 1, 0, -1):
        other = rng.randint(0, index)
        values[index], values[other] = values[other], values[index]
