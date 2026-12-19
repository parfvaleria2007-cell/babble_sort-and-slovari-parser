import random
import time

# ---------- Часть 0. Данные ----------
random.seed(42)
BASE = [random.randint(0, 9999) for _ in range(5000)]

DATA = {
    "A_random":  BASE,
    "B_sorted":  sorted(BASE),
    "C_reverse": sorted(BASE, reverse=True),
    "D_nearly":  None,
    "E_dups":    [random.randint(0, 49) for _ in range(5000)],
}

D = sorted(BASE)
for _ in range(50):
    i = random.randint(0, len(D) - 2)
    D[i], D[i + 1] = D[i + 1], D[i]
DATA["D_nearly"] = D


# ---------- Часть 1. Базовый пузырёк ----------
def bubble_sort(a):
    a = a.copy()
    n = len(a)
    cmp_count = 0                                     # счетчик сколько раз сравнили пару чисел
    swap_count = 0                                    # сколько раз поменяли числа местами
    for i in range(n - 1):                            #проходы
        for j in range(n - 1 - i):                    # идем по парам в списке
            cmp_count += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]       # меняем местами
                swap_count += 1
    return a, cmp_count, swap_count


# ---------- Часть 2. Модификации ----------
def bubble_flag(a):
    """Модификация 1: ранний выход, если за проход не было обменов."""
    a = a.copy()
    n = len(a)
    cmp_count = 0
    swap_count = 0
    for i in range(n - 1):
        swapped = False                      # пока ничего не меняли
        for j in range(n - 1 - i):
            cmp_count += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swap_count += 1
                swapped = True               # отмечаем: обмен был
        if not swapped:                      # если обменов НЕ было
            break                            # заканчиваем сортировку
    return a, cmp_count, swap_count


def bubble_border(a):
    """Модификация 2: идём только до позиции последнего обмена."""
    a = a.copy()
    n = len(a)
    cmp_count = 0
    swap_count = 0
    border = n - 1                              # сначала идём до самого конца
    while border > 0:                           # пока есть что проверять
        last = 0                                # обменов на этом проходе ещё не было
        for j in range(border):                 # идём от начала до границы
            cmp_count += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swap_count += 1
                last = j                        # запомнили место обмена
        border = last                           # передвинули границу туда
    return a, cmp_count, swap_count


def shaker_sort(a):
    """Модификация 3: шейкерная сортировка (туда-обратно)."""
    a = a.copy()
    cmp_count = 0                         # счётчик сравнений
    swap_count = 0                        # счётчик перестановок
    left = 0                              # левая граница
    right = len(a) - 1                    # правая граница
    while left < right:                   # пока между границами есть что сортировать
        last = left                       # место последнего обмена (пока обменов нет)
        for j in range(left, right):      # идём вправо
            cmp_count += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swap_count += 1
                last = j                  # запомнили, где меняли
        right = last                      # сдвигаем правую границу
        last = right                      # сбрасываем отметку перед обратным проходом
        for j in range(right, left, -1):  # идём влево
            cmp_count += 1
            if a[j - 1] > a[j]:
                a[j - 1], a[j] = a[j], a[j - 1]
                swap_count += 1
                last = j
        left = last                       # сдвигаем левую границу
    return a, cmp_count, swap_count


def counting_sort(a):
    """Модификация 4: сортировка подсчётом (для малого числа значений)."""
    a = a.copy()
    cmp_count = 0   # значения друг с другом не сравниваем
    swap_count = 0  # обменов нет
    lo = min(a)
    hi = max(a)
    counts = [0] * (hi - lo + 1)
    for x in a:
        counts[x - lo] += 1
    result = []
    for v in range(len(counts)):
        result.extend([v + lo] * counts[v])
    return result, cmp_count, swap_count


# ---------- Вспомогательное ----------
def measure(func, arr):
    start = time.perf_counter()
    res, c, s = func(arr)
    t = time.perf_counter() - start
    return res, c, s, t


def print_table(title, func_new, name_new):
    print()
    print(title)
    print("%-10s | %-9s %-9s %-8s | %-9s %-9s %-8s" %
          ("Набор", "cmp base", "swap base", "t base,c",
           "cmp new", "swap new", "t new,c"))
    print("-" * 80)
    for name, arr in DATA.items():
        r1, c1, s1, t1 = measure(bubble_sort, arr)
        r2, c2, s2, t2 = measure(func_new, arr)
        assert r2 == sorted(arr), "ошибка в " + name_new
        print("%-10s | %-9d %-9d %-8.3f | %-9d %-9d %-8.3f" %
              (name, c1, s1, t1, c2, s2, t2))


def main():
    n = len(BASE)
    print("n =", n)

    # Самопроверка
    print()
    print("Самопроверка базовой сортировки (совпадает с sorted?):")
    for name, arr in DATA.items():
        res, c, s = bubble_sort(arr)
        print(name, res == sorted(arr))

    # Таблица части 1
    print()
    print("Часть 1. Базовый пузырёк")
    print("%-10s | %-10s %-10s %-8s" % ("Набор", "cmp", "swap", "время,с"))
    print("-" * 46)
    for name, arr in DATA.items():
        res, c, s, t = measure(bubble_sort, arr)
        print("%-10s | %-10d %-10d %-8.3f" % (name, c, s, t))
    print("Ожидаемо сравнений n(n-1)/2 =", n * (n - 1) // 2)

    # Часть 2
    print_table("Модификация 1: флаг раннего выхода", bubble_flag, "flag")
    print_table("Модификация 2: граница последнего обмена", bubble_border, "border")
    print_table("Модификация 3: шейкерная сортировка", shaker_sort, "shaker")
    print_table("Модификация 4: сортировка подсчётом", counting_sort, "counting")


if __name__ == "__main__":
    main()
