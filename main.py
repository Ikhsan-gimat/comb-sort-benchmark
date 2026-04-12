import random
import os
import time

"Функция генерации файлов с числами"
def generate_test_files():
    os.makedirs("data", exist_ok=True)

    for i in range(1, 101):
        size = random.randint(100, 10000)#рандомный размер массива
        arr = [random.randint(-10000, 10000) for _ in range(size)]#рандомные числв

        with open(f"data/data_{i}.txt", "w", encoding="utf-8") as file:
            file.write(" ".join(map(str, arr)))#Преобразует массив в строку вида 1 2 3

"Функция чтения из файла"
def read_array_from_file(filename):
    with open(filename, "r", encoding="utf-8") as file:
        return list(map(int, file.read().split()))

"Функиция сортировки"
def comb_sort(arr):
    n = len(arr)
    gap = n
    shrink = 1.3
    swapped = True
    steps = 0

    while gap > 1 or swapped:
        gap = int(gap / shrink)
        if gap < 1:
            gap = 1

        swapped = False
        i = 0

        while i + gap < n:

            # считаем что каждое сравнение элементов как один шаг.
            steps += 1
            if arr[i] > arr[i + gap]:
                arr[i], arr[i + gap] = arr[i + gap], arr[i]
                swapped = True

            i += 1

    return arr, steps
"тест сортировки измеряет время кол-во шагов"
def test_sorting():
    for i in range(1, 101):
        filename = f"data/data_{i}.txt"
        arr = read_array_from_file(filename)
#чтение происходит до замера времени
        start_time = time.perf_counter()#Начало замера времени
        sorted_arr, steps = comb_sort(arr)
        end_time = time.perf_counter()

        execution_time = end_time - start_time

        print(f"Файл: {filename}")
        print(f"Время: {execution_time:.6f} сек")
        print(f"Шаги: {steps}")

generate_test_files()
test_sorting()
#cохраняем в result.txt
def save_results_to_csv(sizes, times, steps_list):
    with open("results.csv", "w", encoding="utf-8") as f:
        f.write("size,time,steps\n")
        for i in range(len(sizes)):
            f.write(f"{sizes[i]},{times[i]},{steps_list[i]}\n")