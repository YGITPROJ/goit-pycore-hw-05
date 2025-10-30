#
#
#

import sys
import os
from collections import Counter


def parse_log_line(line: str) -> dict:
    """Парсить рядок логу та повертає словник з компонентами."""

    try:

        parts = line.split(" ", 3)

        if len(parts) == 4:
            return {
                "date": parts[0],
                "time": parts[1],
                "level": parts[2],
                "message": parts[3].strip(),  # випадок \n в кінці
            }
        else:
            print(f"Попередження: Некоректний формат логу: '{line}'")
            return None
    except Exception as e:
        print(f"Помилка парсингу рядка '{line}': {e}")
        return None


def load_logs(file_path: str) -> list:
    """Завантажує логи з файлу та повертає список словників."""

    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Файл за шляхом '{file_path}' не знайдено.")

    try:
        logs = []
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                if not line.strip():
                    continue

                parsed_line = parse_log_line(line)
                if parsed_line:
                    logs.append(parsed_line)
        return logs
    except IOError as e:
        raise IOError(f"Не вдалося прочитати файл '{file_path}': {e}")
    except Exception as e:
        raise Exception(f"Сталася неочікувана помилка при читанні файлу: {e}")


def filter_logs_by_level(logs: list, level: str) -> list:
    """Фільтрує список логів за заданим рівнем (нечутливо до регістру)"""
    level_lower = level.lower()
    return [log for log in logs if log["level"].lower() == level_lower]


def count_logs_by_level(logs: list) -> dict:
    """Підраховує кількість записів для кожного рівня логування."""

    levels = (log["level"] for log in logs)

    return Counter(levels)


def display_log_counts(counts: dict):
    """Форматує та виводить результати підрахунку у вигляді таблиці."""
    print("Рівень логування | Кількість")
    print("-----------------|----------")
    # {level:<17} - вирівнює текст 'level' по лівому краю у блоці 17 символів
    # {count:>9} - вирівнює 'count' по правому краю у блоці 9 символів
    for level, count in counts.items():
        print(f"{level:<17}| {count:>9}")


def create_dummy_log_if_not_exists(file_path: str):
    """Допоміжна функція: створює тестовий лог-файл, якщо він відсутній, щоб скрипт можна було запустити без помилок."""
    if not os.path.exists(file_path):
        print(f"Попередження: Файл '{file_path}' не знайдено. Створюю тестовий файл.")
        try:
            log_data = (
                "2024-01-22 08:30:01 INFO User logged in successfully.\n"
                "2024-01-22 08:45:23 DEBUG Attempting to connect to the database.\n"
                "2024-01-22 09:00:45 ERROR Database connection failed.\n"
                "2024-01-22 09:15:10 INFO Data export completed.\n"
                "2024-01-22 10:30:55 WARNING Disk usage above 80%.\n"
                "2024-01-22 11:05:00 DEBUG Starting data backup process.\n"
                "2024-01-22 11:30:15 ERROR Backup process failed.\n"
                "2024-01-22 12:00:00 INFO User logged out.\n"
                "2024-01-22 12:45:05 DEBUG Checking system health.\n"
                "Bad log line format\n"
                "2024-01-22 13:30:30 INFO Scheduled maintenance.\n"
            )
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(log_data)
        except IOError as e:
            print(
                f"Критична помилка: Не вдалося створити тестовий файл '{file_path}': {e}"
            )
            sys.exit(1)


def main():

    file_path = "logfile.log"
    filter_level = None

    if len(sys.argv) < 2:
        print("Використання: python task_3.py <шлях_до_файлу_логів> [рівень_логування]")
        print(f"Запускаю приклад з тестовим файлом: '{file_path}'\n")
        # Створюємо тестовий файл, якщо його немає
        create_dummy_log_if_not_exists(file_path)
    else:
        file_path = sys.argv[1]

    if len(sys.argv) > 2:
        filter_level = sys.argv[2]

    try:
        logs = load_logs(file_path)

        counts = count_logs_by_level(logs)
        display_log_counts(counts)

        if filter_level:
            filtered_logs = filter_logs_by_level(logs, filter_level)

            print(f"\nДеталі логів для рівня '{filter_level.upper()}':")
            if not filtered_logs:
                print("Записи для цього рівня відсутні.")
            else:
                for log in filtered_logs:
                    print(f"{log['date']} {log['time']} - {log['message']}")

    except (FileNotFoundError, IOError, Exception) as e:
        print(f"Помилка: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
