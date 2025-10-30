#
#
#

import re
from typing import Callable


def generator_numbers(text: str):
    """Аналізує текст і повертає генератор дійсних чисел (float)."""

    # \d+ - одна або більше цифр
    # \.  - екранована крапка
    # \d+ - одна або більше цифр
    pattern = r"\d+\.\d+"

    for match in re.finditer(pattern, text):
        yield float(match.group(0))


def sum_profit(text: str, func: Callable):
    """Підсумовує числа, отримані від переданої функції-генератора."""

    number_generator = func(text)

    total = sum(number_generator)

    return total


def main():
    print("[ Завдання 2: Доходи ]")

    text = "Загальний дохід працівника складається з декількох частин: 1000.01 як основний дохід, доповнений додатковими надходженнями 27.45 і 324.00 доларів."

    total_income = sum_profit(text, generator_numbers)

    print(f"Загальний дохід: {total_income}")

    text_2 = "Я отримав 3 бонуси: 10.50, 15.75, і ще 2 бонуси по 5.00."
    total_income_2 = sum_profit(text_2, generator_numbers)
    print(f"Додатковий тест (10.50 + 15.75 + 5.00): {total_income_2}")


if __name__ == "__main__":
    main()
