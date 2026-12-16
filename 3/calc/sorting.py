"""Сортировки на месте для массивов целых чисел."""
from .arrays import MIN_VALUE, MAX_VALUE


def out_of_order(left, right, descending):
    """Проверяет, нарушает ли пара заданный порядок."""
    return left < right if descending else left > right


def bubble(values, descending=False):
    """Сдвигает крайний элемент в конец каждого прохода."""
    for end in range(len(values) - 1, 0, -1):
        swapped = False
        for i in range(end):
            if out_of_order(values[i], values[i + 1], descending):
                values[i], values[i + 1] = values[i + 1], values[i]
                swapped = True
        # Если обменов не было, весь массив уже упорядочен.
        if not swapped:
            break


def selection(values, descending=False):
    """Находит очередной минимум или максимум в оставшейся части."""
    for i in range(len(values) - 1):
        best = i
        for j in range(i + 1, len(values)):
            if out_of_order(values[best], values[j], descending):
                best = j
        # Выбранный элемент занимает своё окончательное место.
        values[i], values[best] = values[best], values[i]


def insertion(values, descending=False):
    """Вставляет каждый элемент в упорядоченную левую часть."""
    for i in range(1, len(values)):
        value = values[i]
        j = i
        # Сдвигаем элементы вправо, освобождая место для value.
        while j > 0 and out_of_order(values[j - 1], value, descending):
            values[j] = values[j - 1]
            j -= 1
        values[j] = value


def counting(values, descending=False):
    """Восстанавливает массив по частотам значений."""
    counts = [0] * (MAX_VALUE - MIN_VALUE + 1)
    for value in values:
        counts[value - MIN_VALUE] += 1
    # Направление обхода частот определяет порядок результата.
    indices = range(len(counts))
    position = 0
    for index in reversed(indices) if descending else indices:
        for _ in range(counts[index]):
            values[position] = index + MIN_VALUE
            position += 1


METHODS = {
    "bubble": bubble,
    "selection": selection,
    "insertion": insertion,
    "counting": counting,
}
