# Задание 1. Очистка и регистр
text = "  Привет, Python!  "
clean = text.strip()          # убираем пробелы по краям
print(clean)
print(clean.upper())          # все буквы большие
print(clean.lower())          # все буквы маленькие


# Задание 2. Индексы и срезы
word = "программа"
print(word[0])                # первый символ
print(word[-1])               # последний символ
print(word[:3])               # первые три символа
print(word[::-1])             # слово задом наперёд


# Задание 3. Разбиение и сборка
fio = "Иванов Иван Иванович"
parts = fio.split()           # получаем список из трёх слов
for part in parts:
    print(part)
print(" | ".join(parts))      # склеиваем обратно через |


# Задание 4. Каталог товаров
prices = {"яблоко": 80, "груша": 120}
prices["слива"] = 150         # добавить
prices["яблоко"] = 90         # изменить
del prices["груша"]           # удалить
print(prices)
print(len(prices))            # сколько пар осталось


# Задание 5. Профиль студента
student = {"name": "Аня", "group": "ИВТ-21"}
print(student["name"])
print(student.get("age", "не указан"))   # ключа age нет
print("group" in student)                # есть ли ключ


# Задание 6. Успешные результаты
scores = {"Аня": 85, "Борис": 54, "Вера": 91}
for name, score in scores.items():
    if score >= 60:
        print(f"{name} — {score}")


# Задание 7. Частота слов
line = "москва казань москва"
counts = {}
for city in line.split():
    counts[city] = counts.get(city, 0) + 1
for city, count in counts.items():
    print(city, count)
