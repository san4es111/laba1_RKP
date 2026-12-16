"""Точка входа: ввод и вывод для команд приложения mathtool."""

import math
import sys
import time

from calc import arrays, selection, sorting
from calc import equation, integration, series, stats
from cli import build_parser

MAX_ABS = 10_000
MAX_COUNT = 20


def read_values(path):
    """Читает числа из файла либо из стандартного ввода и проверяет их."""
    values = []
    if path:
        try:
            with open(path, encoding="utf-8-sig") as handle:
                for line in handle:
                    for word in line.split():
                        try:
                            value = float(word)
                        except ValueError:
                            raise ValueError(f"{word} не является числом") from None
                        values.append(value)
        except OSError:
            raise ValueError("файл не открывается") from None
    else:
        for line in sys.stdin:
            for word in line.split():
                try:
                    value = float(word)
                except ValueError:
                    raise ValueError(f"{word} не является числом") from None
                values.append(value)

    if not values:
        raise ValueError("последовательность пуста")
    if len(values) > MAX_COUNT:
        raise ValueError("чисел больше 20")
    for value in values:
        if not math.isfinite(value):
            raise ValueError("число должно быть конечным")
        if abs(value) > MAX_ABS:
            raise ValueError("число вне допустимого диапазона")
    return values


def handle_solve(args):
    """Проверяет входные коэффициенты, решает уравнение и печатает ответ."""
    supplied = (args.a is not None, args.b is not None, args.c is not None)
    if any(supplied) and not all(supplied):
        raise ValueError("укажите все три коэффициента либо ни одного")
    if not any(supplied):
        try:
            a = int(input("Введите A: "))
            b = int(input("Введите B: "))
            c = int(input("Введите C: "))
        except EOFError:
            raise ValueError("ввод завершён до получения всех коэффициентов") from None
        except ValueError:
            raise ValueError("коэффициент не является целым числом") from None
    else:
        a, b, c = args.a, args.b, args.c

    coefficients = {"A": a, "B": b, "C": c}
    equation.validate_coefficients(coefficients)
    kind, discriminant, roots = equation.solve(a, b, c)
    if kind == "линейное":
        print("Уравнение линейное")
        print(f"x = {roots[0]:.3f}")
        return 0
    print("Уравнение квадратное")
    print(f"D = {discriminant}")
    if len(roots) == 2:
        print(f"x1 = {roots[0]:.3f}")
        print(f"x2 = {roots[1]:.3f}")
    elif len(roots) == 1:
        print(f"x = {roots[0]:.3f}")
    else:
        print("Действительных корней нет")
    return 0


def handle_stats(args):
    """Читает последовательность и печатает показатели из таблицы."""
    values = read_values(args.input)
    print(f"Количество: {len(values)}")
    for label, function, form in stats.REPORT:
        value = function(values)
        if value is None:
            print(f"{label}: НЕ СУЩЕСТВУЕТ")
        else:
            print(f"{label}: {value:{form}}")
    return 0


def handle_series(args):
    """Проверяет параметры, суммирует выбранный ряд и печатает ответ."""
    if args.terms is not None:
        if not 1 <= args.terms <= series.MAX_TERMS:
            raise ValueError("количество слагаемых вне диапазона")
    else:
        if not math.isfinite(args.eps) or not 0 < args.eps <= series.MAX_EPS:
            raise ValueError("точность вне диапазона")

    term, formula = series.FORMULAS[args.func]
    if args.terms is not None:
        result, count = series.sum_by_terms(term, args.terms)
    else:
        result, count = series.sum_by_eps(term, args.eps)
    print(formula)
    print(f"Слагаемых: {count}")
    print(f"Сумма ряда: {result:.{series.DIGITS}f}")
    return 0


def handle_integrate(args):
    """Проверяет пределы, вычисляет и печатает численный интеграл."""
    if not math.isfinite(args.start) or not math.isfinite(args.to):
        raise ValueError("предел должен быть конечным числом")
    if args.start >= args.to:
        raise ValueError("начальный предел не меньше конечного")
    if not 1 <= args.steps <= integration.MAX_STEPS:
        raise ValueError("количество шагов вне диапазона")

    function, formula, low, high, closed = integration.FUNCTIONS[args.func]
    if closed:
        outside = args.start < low or args.start > high or args.to < low or args.to > high
    else:
        outside = args.start <= low or args.start >= high or args.to <= low or args.to >= high
    if outside:
        raise ValueError("предел вне промежутка")

    result = integration.integrate(function, args.start, args.to, args.steps)
    print(formula)
    print(f"Значение интеграла: {result:.4f}")
    return 0


def read_array(path):
    """Читает целые числа из UTF-8 файла или до пустой строки в stdin."""
    if path is not None:
        with open(path, encoding="utf-8-sig") as source:
            text = source.read()
    else:
        if sys.stdin.isatty():
            print("Введите числа. Пустая строка завершает ввод.", file=sys.stderr)
        lines = []
        for line in sys.stdin:
            if not line.strip():
                break
            lines.append(line)
        text = " ".join(lines)
    words = text.replace(",", " ").split()
    arrays.validate_count(len(words))
    values = []
    for word in words:
        try:
            value = int(word)
        except ValueError:
            raise ValueError(f"{word} не является целым числом") from None
        if not arrays.MIN_VALUE <= value <= arrays.MAX_VALUE:
            raise ValueError(f"элемент вне диапазона {arrays.MIN_VALUE}..{arrays.MAX_VALUE}")
        values.append(value)
    return values


def write_array(values, path):
    """Выводит массив одной строкой на экран или записывает его в UTF-8."""
    line = " ".join(map(str, values))
    if path is None:
        print(line)
    else:
        with open(path, "w", encoding="utf-8") as target:
            print(line, file=target)
        print(f"Записано элементов: {len(values)} в файл {path}")


def handle_fill(args):
    """Создаёт и выводит массив со случайными значениями."""
    write_array(arrays.fill(args.count, args.min, args.max, args.seed), args.output)
    return 0


def measure(name, operation, parameters):
    """Измеряет только время расчёта и возвращает его результат."""
    start = time.perf_counter()
    result = operation(*parameters)
    elapsed = time.perf_counter() - start
    print(f"Время операции {name}: {elapsed:.6f} с", file=sys.stderr)
    return result


def handle_sort(args):
    """Сортирует массив выбранным методом и выводит результат."""
    values = read_array(args.input)
    measure(f"sort ({args.method})", sorting.METHODS[args.method], (values, args.order == "desc"))
    write_array(values, args.output)
    print("Массив отсортирован.")
    return 0


def handle_search(args):
    """Проверяет порядок и сообщает позицию найденного элемента с единицы."""
    if abs(args.value) > arrays.MAX_SEARCH:
        raise ValueError(f"модуль искомого значения больше {arrays.MAX_SEARCH}")
    values = read_array(args.input)
    if any(values[i - 1] > values[i] for i in range(1, len(values))):
        raise ValueError("массив не упорядочен по возрастанию")
    index = arrays.binary_search(values, args.value)
    if index is None:
        print(f"Значение {args.value} не найдено.", file=sys.stderr)
        return 1
    print(f"Значение {args.value} имеет элемент с индексом {index + 1}.")
    return 0


def handle_select(args):
    """Читает массив и выводит значение порядковой статистики."""
    values = read_array(args.input)
    result = selection.statistic(values, args.rank, args.seed)
    print(f"Значение порядковой статистики: {result}")
    return 0


def handle_shuffle(args):
    """Перемешивает исходный массив и выводит его в нужном формате."""
    values = read_array(args.input)
    arrays.shuffle(values, args.seed)
    write_array(values, args.output)
    print("Массив перемешан.")
    return 0


HANDLERS = {
    "select": handle_select,
    "shuffle": handle_shuffle,
    "search": handle_search,
    "sort": handle_sort,
    "fill": handle_fill,
    "solve": handle_solve,
    "stats": handle_stats,
    "series": handle_series,
    "integrate": handle_integrate,
}


def main(argv=None):
    """Разбирает аргументы, вызывает команду и возвращает код завершения."""
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command is None:
        parser.print_help()
        return 0
    try:
        return HANDLERS[args.command](args)
    except (OSError, ValueError) as error:
        print(f"ОШИБКА: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
