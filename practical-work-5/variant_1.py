# Файл: variant_1.py
# Практическая работа №5, задание по варианту 1.
# Данные: список оценок студентов (числа от 3 до 5).
# Операции: найти средний балл; отфильтровать только пятёрки;
# преобразовать оценки в текстовые значения.

# Исходные данные: список оценок студентов.
grades = [5, 4, 3, 5, 5, 4, 3, 5, 4, 5]

print("Исходный список оценок:")
print(grades)

# Обращение к элементу списка по индексу.
print("\nПервая оценка (индекс 0):", grades[0])

# Получение среза: первые пять оценок.
print("Срез: первые пять оценок:", grades[:5])

# Добавление новой оценки в конец списка.
grades.append(4)
print("\nСписок после добавления оценки 4:", grades)

# Изменение элемента: исправляем оценку с индексом 2 на 4.
grades[2] = 4
print("Список после изменения оценки с индексом 2:", grades)

# Удаление последнего элемента.
removed_grade = grades.pop()
print("Удаленная оценка:", removed_grade)
print("Список после удаления:", grades)

# Обход коллекции в цикле.
print("\nОбход списка в цикле:")
for grade in grades:
    print("Оценка:", grade)

# Множество: удаление дубликатов.
unique_grades = set(grades)
print("\nМножество уникальных оценок:", unique_grades)

# Проверка вхождения элемента во множество.
print("Есть ли пятёрки среди оценок:", 5 in unique_grades)

# Операции над множествами.
excellent_grades = {5}
print("Пересечение с множеством {5}:", unique_grades & excellent_grades)
print("Разность (оценки, отличные от 5):", unique_grades - excellent_grades)
print("Объединение с множеством {2}:", unique_grades | {2})

# Средний балл.
average_grade = sum(grades) / len(grades)
print("\nСредний балл:", round(average_grade, 2))

# Словарь со статистикой по оценкам.
stats = {}
stats["count"] = len(grades)
stats["average"] = round(average_grade, 2)
stats["max"] = max(grades)
stats["min"] = min(grades)

# Доступ по ключу и изменение значения.
print("\nСредний балл из словаря stats:", stats["average"])
stats["average"] = round(average_grade, 1)
print("Словарь stats после изменения:", stats)
print("Ключи словаря stats:", list(stats.keys()))
print("Значения словаря stats:", list(stats.values()))

# Фильтрация: только пятёрки (генератор списка).
fives = [grade for grade in grades if grade == 5]
print("\nТолько пятёрки:", fives)
print("Количество пятёрок:", len(fives))

# Преобразование: оценки в текстовые значения.
grade_names = {5: "отлично", 4: "хорошо", 3: "удовлетворительно"}
text_grades = [grade_names[grade] for grade in grades]
print("\nОценки в текстовом виде:")
for item in text_grades:
    print(item)

# Сортировка оценок по убыванию.
sorted_grades = sorted(grades, reverse=True)
print("\nОценки, отсортированные по убыванию:", sorted_grades)
