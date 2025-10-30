#
#
#


def caching_fibonacci():
    """Створює функцію для обчислення чисел Фібоначчі з кешуванням"""

    cache = {}

    def fibonacci(n):
        """Внутрішня рекурсивна функція"""

        if n <= 0:
            return 0
        if n == 1:
            return 1

        if n in cache:
            return cache[n]

        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)

        return cache[n]

    return fibonacci


def main():
    print("[ Завдання 1: Фібоначчі ]")

    fib = caching_fibonacci()

    print(f"fib(10) = {fib(10)}")
    print(f"fib(15) = {fib(15)}")

    print(f"Повторний виклик fib(10) = {fib(10)}")


if __name__ == "__main__":
    main()
