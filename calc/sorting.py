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


def quick(values, descending=False):
    """Сортирует массив разбиениями Хоара с опорным из середины."""
    _quick_sort(values, 0, len(values) - 1, descending)


def _quick_sort(values, left, right, descending):
    while left < right:
        pivot = values[(left + right) // 2]
        i, j = left, right

        while i <= j:
            while out_of_order(pivot, values[i], descending):
                i += 1
            while out_of_order(values[j], pivot, descending):
                j -= 1
            if i <= j:
                values[i], values[j] = values[j], values[i]
                i += 1
                j -= 1

        # Рекурсия только для меньшей части ограничивает глубину стека.
        if j - left < right - i:
            _quick_sort(values, left, j, descending)
            left = i
        else:
            _quick_sort(values, i, right, descending)
            right = j


def merge(values, descending=False):
    """Стабильно сортирует массив последовательным слиянием половин."""
    _merge_sort(values, 0, len(values) - 1, descending)


def _merge_sort(values, left, right, descending):
    if left >= right:
        return
    middle = (left + right) // 2
    _merge_sort(values, left, middle, descending)
    _merge_sort(values, middle + 1, right, descending)
    _merge_halves(values, left, middle, right, descending)


def _merge_halves(values, left, middle, right, descending):
    merged = []
    i, j = left, middle + 1
    while i <= middle and j <= right:
        if out_of_order(values[i], values[j], descending):
            merged.append(values[j])
            j += 1
        else:
            # При равенстве сохраняем исходный порядок элементов.
            merged.append(values[i])
            i += 1

    merged.extend(values[i:middle + 1])
    merged.extend(values[j:right + 1])
    values[left:right + 1] = merged


def heap(values, descending=False):
    """Сортирует массив, последовательно перенося корень кучи в конец."""
    size = len(values)
    for root in range(size // 2 - 1, -1, -1):
        _sift_down(values, root, size, descending)

    for end in range(size - 1, 0, -1):
        values[0], values[end] = values[end], values[0]
        _sift_down(values, 0, end, descending)


def _sift_down(values, root, size, descending):
    while True:
        selected = root
        left_child = 2 * root + 1
        for child in (left_child, left_child + 1):
            if child < size and out_of_order(values[child], values[selected], descending):
                selected = child
        if selected == root:
            return

        values[root], values[selected] = values[selected], values[root]
        root = selected


METHODS = {
    "bubble": bubble,
    "selection": selection,
    "insertion": insertion,
    "counting": counting,
    "quick": quick,
    "merge": merge,
    "heap": heap,
}
