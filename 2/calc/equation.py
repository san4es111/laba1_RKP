"""Проверка коэффициентов и решение линейных и квадратных уравнений."""

import math

MAX_VALUE = 10_000


def validate_coefficients(coefficients):
    """Проверяет диапазон коэффициентов и наличие неизвестной."""
    for name, value in coefficients.items():
        if abs(value) > MAX_VALUE:
            raise ValueError(f"коэффициент {name} вне допустимого диапазона")
    if coefficients["A"] == 0 and coefficients["B"] == 0:
        raise ValueError("это не уравнение, неизвестное отсутствует")


def solve(a, b, c):
    """Возвращает вид уравнения, дискриминант и список действительных корней."""
    if a == 0:
        return "линейное", None, [-c / b]
    discriminant = b * b - 4 * a * c
    if discriminant > 0:
        root = math.sqrt(discriminant)
        return "квадратное", discriminant, [(-b + root) / (2 * a), (-b - root) / (2 * a)]
    if discriminant == 0:
        return "квадратное", discriminant, [-b / (2 * a)]
    return "квадратное", discriminant, []

def solve_4(a,b,c):
    r1 = 0
    r2 = 0
    n= 0
    while n <= 2:
        for i in range(-2000,2000,1):
            i = i/1000
            if -0.01 < a*i**4 + b*i** 2 + c < 0.01:
                if n == 0:
                    r1= i
                    n += 1
                else: 
                    r2 = i
                    n += 1
    return r1, r2


if __name__ =="__main__":
    a,b = solve_4(-1, 2, 1)
    print(a, b)