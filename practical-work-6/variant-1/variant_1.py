# Практическая работа №6, задание по варианту 1.
# Данные: текстовый файл notes.txt со строками наблюдений
# и CSV-файл weather.csv с полями date, temp.
# Результат: количество непустых строк и средняя температура
# сохраняются в файл summary.json.

import csv
import json
import sys
from pathlib import Path

# Имена входных и выходного файлов.
NOTES_FILE = "notes.txt"
WEATHER_FILE = "weather.csv"
SUMMARY_FILE = "summary.json"

# Обязательные столбцы CSV-файла с погодой.
REQUIRED_COLUMNS = {"date", "temp"}


def read_notes(file_name):
    """Читает текстовый файл в кодировке UTF-8."""

    path = Path(file_name)

    if not path.exists():
        raise FileNotFoundError(f"Файл {file_name} не найден.")

    with path.open("r", encoding="utf-8") as file:
        lines = file.readlines()

    if len(lines) == 0 or all(line.strip() == "" for line in lines):
        raise ValueError(f"Файл {file_name} пустой или содержит только пустые строки.")

    return lines


def count_non_empty_lines(lines):
    """Считает количество непустых строк."""

    count = 0
    for line in lines:
        if line.strip() != "":
            count += 1
    return count


def read_weather(file_name):
    """Читает CSV-файл с температурами."""

    path = Path(file_name)

    if not path.exists():
        raise FileNotFoundError(f"Файл {file_name} не найден.")

    with path.open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        if reader.fieldnames is None:
            raise ValueError(f"Файл {file_name} пустой или не содержит заголовок CSV.")

        actual_columns = set()
        for name in reader.fieldnames:
            if name is not None:
                actual_columns.add(name.strip().lower())

        missing_columns = REQUIRED_COLUMNS - actual_columns
        if missing_columns:
            missing_text = ", ".join(sorted(missing_columns))
            raise ValueError(
                f"В файле {file_name} отсутствуют обязательные столбцы: {missing_text}."
            )

        rows = []
        for row in reader:
            clean_row = {}
            for key, value in row.items():
                if key is None:
                    continue
                clean_row[key.strip().lower()] = value.strip() if isinstance(value, str) else ""
            rows.append(clean_row)

    if len(rows) == 0:
        raise ValueError(f"Файл {file_name} не содержит строк данных после заголовка.")

    return rows


def average_temperature(rows):
    """Считает среднюю температуру, пропуская некорректные строки."""

    total = 0.0
    count = 0
    invalid_rows = 0

    for row in rows:
        temp_text = row.get("temp", "").replace(",", ".")
        try:
            temp = float(temp_text)
        except ValueError:
            invalid_rows += 1
            continue
        total += temp
        count += 1

    average = round(total / count, 2) if count > 0 else 0.0
    return average, count, invalid_rows


def main():
    """Главная функция программы."""

    try:
        notes_lines = read_notes(NOTES_FILE)
        weather_rows = read_weather(WEATHER_FILE)
    except FileNotFoundError as error:
        print(f"Ошибка: {error}")
        return 1
    except ValueError as error:
        print(f"Ошибка данных: {error}")
        return 1

    non_empty = count_non_empty_lines(notes_lines)
    average, valid_rows, invalid_rows = average_temperature(weather_rows)

    summary = {
        "non_empty_notes_lines": non_empty,
        "valid_weather_rows": valid_rows,
        "average_temp": average,
        "invalid_weather_rows": invalid_rows,
    }

    try:
        with open(SUMMARY_FILE, "w", encoding="utf-8") as file:
            json.dump(summary, file, ensure_ascii=False, indent=2)
    except OSError as error:
        print(f"Ошибка сохранения отчёта: {error}")
        return 1

    print(f"Непустых строк наблюдений: {non_empty}")
    print(f"Корректных записей о температуре: {valid_rows}")
    print(f"Средняя температура: {average:.2f}")
    print(f"Некорректных строк погоды: {invalid_rows}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
