"""Настройка разбора параметров приложения mathtool."""

import argparse

from calc.arrays import MIN_VALUE, MAX_VALUE
from calc.sorting import METHODS
from calc.integration import FUNCTIONS
from calc.series import FORMULAS


def build_parser():
    """Создаёт разборщик команд и их параметров."""
    parser = argparse.ArgumentParser(
        prog="mathtool",
        description="Решение уравнений и обработка числовых рядов.",
        allow_abbrev=False,
    )
    commands = parser.add_subparsers(dest="command")

    solve = commands.add_parser("solve", help="решить уравнение", allow_abbrev=False)
    solve.add_argument("-a", type=int, help="коэффициент A")
    solve.add_argument("-b", type=int, help="коэффициент B")
    solve.add_argument("-c", type=int, help="коэффициент C")

    stats = commands.add_parser("stats", help="показатели последовательности", allow_abbrev=False)
    stats.add_argument("--input", help="файл с числами; без параметра читается stdin")

    series = commands.add_parser("series", help="суммировать ряд", allow_abbrev=False)
    series.add_argument("--func", choices=sorted(FORMULAS), required=True)
    stop = series.add_mutually_exclusive_group(required=True)
    stop.add_argument("--terms", type=int, help="количество слагаемых")
    stop.add_argument("--eps", type=float, help="точность суммирования")

    intervals = []
    for name, (_, formula, low, high, closed) in FUNCTIONS.items():
        left, right = ("[", "]") if closed else ("(", ")")
        intervals.append(
            f"  {name}: {formula}, допустимые пределы {left}{low:g}; {high:g}{right}"
        )

    integrate = commands.add_parser(
        "integrate",
        help="вычислить интеграл",
        allow_abbrev=False,
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="Допустимые функции и пределы:\n" + "\n".join(intervals),
    )
    integrate.add_argument("--func", choices=sorted(FUNCTIONS), required=True)
    integrate.add_argument("--from", dest="start", type=float, required=True, help="нижний предел")
    integrate.add_argument("--to", type=float, required=True, help="верхний предел")
    integrate.add_argument("--steps", type=int, required=True, help="число прямоугольников")
    fill = commands.add_parser("fill", help="создать случайный массив", allow_abbrev=False)
    fill.add_argument("-c", "--count", type=int, required=True, help="число элементов")
    fill.add_argument("--min", type=int, default=MIN_VALUE, help="нижняя граница")
    fill.add_argument("--max", type=int, default=MAX_VALUE, help="верхняя граница")
    fill.add_argument("--seed", type=int, help="начальное значение генератора")
    fill.add_argument("-o", "--output", help="файл для записи массива")

    sort = commands.add_parser("sort", help="отсортировать массив", allow_abbrev=False)
    sort.add_argument("-m", "--method", choices=METHODS, required=True)
    sort.add_argument("--order", choices=("asc", "desc"), default="asc")
    sort.add_argument("-i", "--input", help="файл с массивом")
    sort.add_argument("-o", "--output", help="файл для записи массива")

    search = commands.add_parser("search", help="двоичный поиск", allow_abbrev=False)
    search.add_argument("-v", "--value", type=int, required=True, help="искомое значение")
    search.add_argument("-i", "--input", help="файл с массивом по возрастанию")

    select = commands.add_parser("select", help="найти порядковую статистику", allow_abbrev=False)
    select.add_argument("-k", "--rank", type=int, required=True, help="номер статистики с единицы")
    select.add_argument("-i", "--input", help="файл с массивом")
    select.add_argument("--seed", type=int, help="начальное значение генератора")

    shuffle = commands.add_parser("shuffle", help="перемешать массив", allow_abbrev=False)
    shuffle.add_argument("-i", "--input", help="файл с массивом")
    shuffle.add_argument("--seed", type=int, help="начальное значение генератора")
    shuffle.add_argument("-o", "--output", help="файл для записи массива")
    return parser
