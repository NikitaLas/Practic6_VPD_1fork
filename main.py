# main.py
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


def print_matrix(mat=None):
    """Красивый табличный вывод массива на экран."""
    target = mat if mat is not None else matrix
    if target is None or len(target) == 0:
        print("Массив ещё не создан.")
        return
    print("\nТекущий массив:")
    for row in target:
        print(" ".join(f"{val:4}" for val in row))


# Функция 4: Сумма элементов, имеющих оба нечётных индекса
def sum_odd_index_elements(matrix):
    total = 0
    h = len(matrix)
    w = len(matrix[0])
    elements = []
    for i in range(1, h, 2):
        for j in range(1, w, 2):
            total += matrix[i][j]
            elements.append((i, j, matrix[i][j]))
    print(f"Элементы с обоими нечётными индексами [i, j, val]: {elements}")
    print(f"Сумма: {total}")


# Функция 6: Сумма элементов каждого столбца и строки
def func_6():
    h = len(matrix)
    w = len(matrix[0])
    print("Суммы по строкам:")
    for i in range(h):
        print(f"  Строка {i}: {sum(matrix[i])}")
    print("Суммы по столбцам:")
    for j in range(w):
        col_sum = sum(matrix[i][j] for i in range(h))
        print(f"  Столбец {j}: {col_sum}")


# Функция 9: Сумма элементов выше главной диагонали
def func_9():
    h = len(matrix)
    w = len(matrix[0])
    total = 0
    elements = []
    for i in range(h):
        for j in range(i + 1, w):
            total += matrix[i][j]
            elements.append(matrix[i][j])
    print(f"Элементы выше главной диагонали: {elements}")
    print(f"Сумма: {total}")


# Функция 11: Количество отрицательных элементов ниже главной диагонали
def func_11():
    h = len(matrix)
    w = len(matrix[0])
    count = 0
    elements = []
    for i in range(h):
        for j in range(min(i, w)):
            if matrix[i][j] < 0:
                count += 1
                elements.append((i, j, matrix[i][j]))
    print(f"Отрицательные элементы ниже главной диагонали: {elements}")
    print(f"Количество: {count}")


# Функция 19: Поменять местами первый и последний столбец
def func_19():
    h = len(matrix)
    w = len(matrix[0])
    if w < 2:
        print("В массиве меньше 2 столбцов. Обмен невозможен.")
        return
    modified = copy.deepcopy(matrix)
    for i in range(h):
        modified[i][0], modified[i][w - 1] = modified[i][w - 1], modified[i][0]
    print("Массив после замены первого и последнего столбца:")
    print_matrix(modified)


def functions_menu():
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

        if sub_choice in ("а", "a"):
            func_4()
        elif sub_choice in ("б", "b"):
            func_6()
        elif sub_choice in ("в", "v", "c"):
            func_9()
        elif sub_choice in ("г", "g", "d"):
            func_11()
        elif sub_choice in ("д", "d"):
            func_19()
        elif sub_choice in ("е", "e"):
            break
        else:
            print("Неверный пункт. Выберите букву от а до е.")

def main():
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
            print(f"Размерность установлена: {h} строк x {w} столбцов.")
        elif choice == "2":
            if h <= 0 or w <= 0:
                print("Сначала укажите размеры в пункте 1!")
            else:
                create_matrix(h, w)
        elif choice == "3":
            print_matrix()
        elif choice == "4":
            functions_menu()
        elif choice == "5":
            print("Выход из программы. До свидания!")
            break
        else:
            print("Неверный пункт. Введите число от 1 до 5.")


if __name__ == "__main__":
    main()
