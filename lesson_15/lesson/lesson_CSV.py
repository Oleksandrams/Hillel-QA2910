import csv

# Дані для запису у CSV-файл
data = [
    ['Name', 'Age', 'City'],
    ['John', 30, 'New York'],
    ['Alice', 25, 'Los Angeles'],
    ['Bob', 35, 'Chicago']
]

# Відкриття CSV-файлу для запису
with open('output.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerows(data)

with open('data01.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerows(data)

with open('data02.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerows(data)

# Відкриття CSV-файлу для читання
print('Відкриття CSV-файлу для читання:')
with open('data01.csv', newline='') as csvfile:
    reader = csv.reader(csvfile) # читає рядки CSV-файлу
    print(reader)
    for row in reader:
        print(', '.join(row))

# Розділювачі:
# Вказуємо розділювач як крапка з комою
print('Вказуємо розділювач як крапка з комою:')
with open('output.csv', newline='') as csvfile:
    reader = csv.reader(csvfile, delimiter=';')
    for row in reader:
        print(', '.join(row))

# Використання лапок:
# Вказуємо використання лапок
data = [
    ['Name', 'Age', 'City'],
    ['John', 30, 'New York'],
    ['"Alice"', 25, 'Los Angeles'],  # лапки використовуються для текстового значення
    ['Bob', 35, 'Chicago']
]

# Запис даних у CSV-файл з використанням лапок
with open('output2.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile, quoting=csv.QUOTE_ALL)
    writer.writerows(data)

# Діалекти
# Визначення діалекту
csv.register_dialect('my_dialect', delimiter=';', quoting=csv.QUOTE_MINIMAL)

# Відкриття CSV-файлу з використанням визначеного діалекту
print('Відкриття CSV-файлу з використанням визначеного діалекту:')
with open('data02.csv', newline='') as csvfile:
    reader = csv.reader(csvfile, dialect='my_dialect')
    for row in reader:
        print(', '.join(row))