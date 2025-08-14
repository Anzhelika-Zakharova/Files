# Задание 1: Основы работы с файлами
# Создайте текстовый файл notes.txt и запишите в него 3 строки: ваше имя,
# любимый фильм и любимую книгу.
# Прочитайте файл notes.txt и выведите его содержимое на экран.
# Допишите в файл notes.txt строку с вашим хобби.
# Снова прочитайте файл и убедитесь, что новая строка добавилась.

with open("notes.txt", "w") as file:
    file.write("Анжелика\n")
    file.write("Зeленая книга\n")
    file.write("Основы Pyhon\n")

def readFile():
    with open("notes.txt", "r") as file:
        for line in file:
            print(line)

# readFile()

with open("notes.txt", "a") as file:
    file.write("Моё хобби")

# readFile()


# Задание 2: Обработка CSV
# Создайте CSV-файл students.csv с данными студентов в формате:
# Имя,Возраст,Средний балл
# Иван,20,4.8
# Мария,19,5.0
# Алексей,21,4.5
# Прочитайте файл students.csv и выведите данные в формате:
# "Студент {Имя}, возраст {Возраст}, средний балл {Средний балл}"
# .
# Добавьте в файл нового студента (любые данные).
# Выведите обновлённый список студентов.

import csv

# FILE = "students.csv"

# students = [
#     ["Иван", 20, 4.8],
#     ["Мария", 19, 5.0],
#     ["Алексей", 21, 4.5]
# ]

# with open(FILE, "w") as file:
#     columns = ["Имя", "Возраст", "Средний балл"]
#     writer = csv.writer(file)
#     writer.writerows(students)

# def readCsvFile():
#     with open(FILE, "r") as file:
#         reader = csv.reader(file)
#         for row in reader:
#             print(f"Студент {row[0]} ,возраст {row[1]}, средний балл {row[2]}")

# # readCsvFile()

# with open(FILE, "a") as file:
#     newStudent = ["Андрей", 23, 5.1]
#     writer = csv.writer(file)
#     writer.writerow(newStudent)

# readCsvFile()


# Задание 3: Поиск и фильтрация в файле
# Создайте файл products.csv с данными товаров:
# Название,Цена,Количество
# Хлеб,50,10
# Молоко,80,5
# Яблоки,120,15
# Напишите программу, которая:
# Считывает данные из файла.
# Выводит товары, цена которых больше 70.
# Записывает отфильтрованные товары в новый файл expens

FILE = "products.csv"

products = [
    {"Название": "Хлеб", "Цена": 50, "Количество": 10},
    {"Название": "Молоко", "Цена": 80, "Количество": 5},
    {"Название": "Яблоки", "Цена": 120, "Количество": 15}
]

with open(FILE, "w", newline="") as file:
    fields = ["Название","Цена","Количество"]
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(products)

def filter():
    expensive = []
    with open(FILE, "r", newline="") as file:
        reader = csv.DictReader(file)
        for line in reader:
            if int(line["Цена"]) > 70:
                expensive.append(line)
                print(f"{line['Название']} - {line['Цена']}")
    
    with open("expensive_products.csv", "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(expensive)

# filter()