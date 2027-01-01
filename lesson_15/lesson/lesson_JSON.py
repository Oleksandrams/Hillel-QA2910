import json

# Відкриття JSON-файлу для зчитування
with open('data.json', 'r') as file:
    data = json.load(file)

# Виведення зчитаних даних
print(data)

# JSON-рядок
json_string = '{"name": "John", "age": 30, "city": "New York"}'

# Розбір JSON-рядка
data = json.loads(json_string) # data буде словником Python, який відображає об'єкт JSON

# Виведення розібраних даних
print(data)

# Запис - json.dump() для запису JSON у файл та json.dumps() для перетворення об'єктів Python у JSON-рядок
# Дані для запису у JSON-файл
data = {
    "name": "JohnFile",
    "age": 25,
    "city": "New York"
}

# Запис JSON-даних у файл
with open('data.json', 'w') as file:
    json.dump(data, file, indent=4)


# Дані для перетворення у JSON-рядок
data = {
    "name": "John",
    "age": 30,
    "city": "New York"
}

# Перетворення об'єктів Python у JSON-рядок
json_string = json.dumps(data, indent=4)

# Виведення JSON-рядка
print(json_string)