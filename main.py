# main.py
"""Работа с двумерным массивом (Вариант 16)."""

import copy
import random

MIN_RANDOM = -100
MAX_RANDOM = 100


def read_int(prompt, min_value=None):
    """Запрашивает целое число, пока ввод не станет корректным."""
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Ошибка: введите целое число.")
            continue
        if min_value is not None and value < min_value:
            print(f"Число должно быть не меньше {min_value}.")
            continue
        return value


def input_size():
    """Ввод количества строк и столбцов двумерного массива."""
    h = read_int("Введите количество строк (высоту): ", min_value=1)
    w = read_int("Введите количество столбцов (ширину): ", min_value=1)
    return h, w


def create_matrix_manual(h, w):
    """Создание массива вручную с показом индексов."""
    return [
        [read_int(f"Элемент под индексом [{i}][{j}]: ") for j in range(w)]
        for i in range(h)
    ]


def create_matrix_random(h, w):
    """Создание массива случайными целыми числами."""
    return [
        [random.randint(MIN_RANDOM, MAX_RANDOM) for _ in range(w)]
        for _ in range(h)
    ]


def create_matrix(h, w):
    """Меню создания массива. Возвращает новый массив или None при выходе."""
    while True:
        print("\n--- Создание массива ---")
        print("1. Вручную")
        print(f"2. Автоматически (случайные целые числа от {MIN_RANDOM} до {MAX_RANDOM})")
        print("3. Назад")
        choice = input("Выберите пункт: ").strip()

        if choice == "1":
            matrix = create_matrix_manual(h, w)
            print("Массив успешно введён вручную.")
            return matrix
        if choice == "2":
            matrix = create_matrix_random(h, w)
            print(f"Массив успешно заполнен случайными числами от {MIN_RANDOM} до {MAX_RANDOM}.")
            return matrix
        if choice == "3":
            return None
        print("Неверный пункт, попробуйте снова.")


def print_matrix(matrix):
    """Табличный вывод массива на экран."""
    if not matrix:
        print("Массив ещё не создан.")
        return

    width = max(len(str(val)) for row in matrix for val in row) + 1
    print("\nТекущий массив:")
    for row in matrix:
        print(" ".join(f"{val:{width}}" for val in row))


def sum_odd_index_elements(matrix):
    """Задание 4: сумма элементов, у которых оба индекса нечётные.

    Возвращает (сумма, список кортежей (i, j, значение)).
    """
    elements = [
        (i, j, matrix[i][j])
        for i in range(1, len(matrix), 2)
        for j in range(1, len(matrix[0]), 2)
    ]
    total = sum(val for _, _, val in elements)
    return total, elements


def row_col_sums(matrix):
    """Задание 6: суммы элементов каждой строки и каждого столбца.

    Возвращает (суммы по строкам, суммы по столбцам).
    """
    rows = [sum(row) for row in matrix]
    cols = [sum(row[j] for row in matrix) for j in range(len(matrix[0]))]
    return rows, cols


def sum_above_diagonal(matrix):
    """Задание 9: сумма элементов выше главной диагонали.

    Возвращает (сумма, список элементов).
    """
    elements = [
        matrix[i][j]
        for i in range(len(matrix))
        for j in range(i + 1, len(matrix[0]))
    ]
    return sum(elements), elements


def count_negative_below_diagonal(matrix):
    """Задание 11: отрицательные элементы ниже главной диагонали.

    Возвращает (количество, список кортежей (i, j, значение)).
    """
    w = len(matrix[0])
    elements = [
        (i, j, matrix[i][j])
        for i in range(len(matrix))
        for j in range(min(i, w))
        if matrix[i][j] < 0
    ]
    return len(elements), elements


def swap_first_last_columns(matrix):
    """Задание 19: меняет местами первый и последний столбцы.

    Возвращает новый массив (исходный не изменяется) или None,
    если в массиве меньше двух столбцов.
    """
    if len(matrix[0]) < 2:
        return None
    modified = copy.deepcopy(matrix)
    for row in modified:
        row[0], row[-1] = row[-1], row[0]
    return modified




def show_odd_index_sum(matrix):
    total, elements = sum_odd_index_elements(matrix)
    print(f"Элементы с обоими нечётными индексами [i, j, val]: {elements}")
    print(f"Сумма: {total}")


def show_row_col_sums(matrix):
    rows, cols = row_col_sums(matrix)
    print("Суммы по строкам:")
    for i, value in enumerate(rows):
        print(f"  Строка {i}: {value}")
    print("Суммы по столбцам:")
    for j, value in enumerate(cols):
        print(f"  Столбец {j}: {value}")


def show_sum_above_diagonal(matrix):
    total, elements = sum_above_diagonal(matrix)
    print(f"Элементы выше главной диагонали: {elements}")
    print(f"Сумма: {total}")


def show_negative_below_diagonal(matrix):
    count, elements = count_negative_below_diagonal(matrix)
    print(f"Отрицательные элементы ниже главной диагонали: {elements}")
    print(f"Количество: {count}")

def show_swapped_columns(matrix):
    modified = swap_first_last_columns(matrix)
    if modified is None:
        print("В массиве меньше 2 столбцов. Обмен невозможен.")
        return
    print("Массив после замены первого и последнего столбца:")
    print_matrix(modified)



FUNCTION_MENU = {
    "а": show_odd_index_sum, "a": show_odd_index_sum,
    "б": show_row_col_sums, "b": show_row_col_sums,
    "в": show_sum_above_diagonal, "v": show_sum_above_diagonal,
    "г": show_negative_below_diagonal, "g": show_negative_below_diagonal,
    "д": show_swapped_columns, "d": show_swapped_columns,
}

def functions_menu(matrix):
    """Подменю выполнения функций (пункты а-е)."""
    if matrix is None:
        print("Ошибка: массив ещё не создан. Сначала выполните пункты 1 и 2!")
        return

    while True:
        print("\n--- Меню функций (Вариант 16) ---")
        print("а. Сумма элементов с обоими нечётными индексами (Задание 4)")
        print("б. Сумма элементов каждого столбца и строки (Задание 6)")
        print("в. Сумма элементов выше главной диагонали (Задание 9)")
        print("г. Количество отрицательных элементов ниже главной диагонали (Задание 11)")
        print("д. Поменять местами первый и последний столбец (Задание 19)")
        print("е. Назад")
        sub_choice = input("Выберите подпункт (а-е): ").strip().lower()

        if sub_choice in ("е", "e"):
            break
        action = FUNCTION_MENU.get(sub_choice)
        if action:
            action(matrix)
        else:
            print("Неверный пункт. Выберите букву от а до е.")


# main menu

def main():
    matrix = None
    h, w = 0, 0

    while True:
        print("\n========== ГЛАВНОЕ МЕНЮ ==========")
        print("1. Ввод размера массива")
        print("2. Создание массива")
        print("3. Просмотр созданного массива")
        print("4. Выполнение функций")
        print("5. Выход")
        choice = input("Выберите пункт меню (1-5): ").strip()

        if choice == "1":
            h, w = input_size()
            matrix = None  # старый массив больше не подходит по размерам
            print(f"Размерность установлена: {h} строк x {w} столбцов.")
        elif choice == "2":
            if h <= 0 or w <= 0:
                print("Сначала укажите размеры в пункте 1!")
            else:
                new_matrix = create_matrix(h, w)
                if new_matrix is not None:
                    matrix = new_matrix
        elif choice == "3":
            print_matrix(matrix)
        elif choice == "4":
            functions_menu(matrix)
        elif choice == "5":
            print("Выход из программы. До свидания!")
            break
        else:
            print("Неверный пункт. Введите число от 1 до 5.")


if __name__ == "__main__":
    main()
