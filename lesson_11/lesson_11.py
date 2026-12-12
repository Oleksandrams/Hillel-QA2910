def divide_numbers(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print(f"Помилка ділення {a} на {b}: Ділення на нуль.")
    else:
        print(f"Результат ділення {a} на {b}: {result}")

# Приклад виклику функції
divide_numbers(10, 2)
divide_numbers(5, 0)

print(f'\n************************************')

def divide_numbers01(a: int, b: int):
    try:
        result = a / b
    except ZeroDivisionError as zde:
        print(f"Помилка ділення на нуль: {zde}")
    except TypeError as ve:
        print(f"Помилка значення: {ve}")
    except Exception as e:
        print(f"Інша помилка: {e}")
    else:
        print(f"Результат: {result}")
    finally:
        print(f"Цей блок виконається завжди\n")

# Виклик функції з різними аргументами
divide_numbers01(10, 2)     # Результат: 5.0
divide_numbers01(10, 0)     # Помилка ділення на нуль: division by zero
divide_numbers01(10, "asd") # Помилка значення: Дільник повинен бути числом.
divide_numbers01(10, True)  # Результат: 10.0
divide_numbers01(10, 0.5)   # Результат: 20.0

print(f'\n************************************')

def divide_numbers02(a, b):
    try:
        result = a / b
    except Exception as e:
        print(f'Помилка: {e}')
    else:
        print(f"Результат ділення {a} на {b}: {result}")

# Приклад виклику функції
divide_numbers02(10, 2)
divide_numbers02(5, 0)
divide_numbers02(10, "asd")

print(f'\n************************************')

def check_age(age):
    if age < 0:
        raise ValueError("Вік не може бути від'ємним")

try:
    user_age = int(input("Введіть ваш вік: "))
    check_age(user_age)
    print(f"Ваш вік: {user_age}")
except ValueError as ve:
    print(f"Помилка: {ve}")

print(f'\n************************************')

class TooLargeValueError(Exception):
    def __init__(self, value, limit):
        self.value = value
        self.limit = limit
        message = f"Значення {value} перевищує ліміт {limit}"
        super().__init__(message)

# Приклад використання власного виключення
try:
    limit = 100
    user_input = int(input("Введіть число: "))

    if user_input > limit:
        raise TooLargeValueError(user_input, limit)
    else:
        print("Дякую! Ви ввели припустиме значення.")
except TooLargeValueError as e:
    print(f"Помилка: {e}")
except ValueError:
    print("Помилка: Будь ласка, введіть ціле число.")

print(f'\n************************************')
# Конструкція with

with open("example.txt", mode = "r", encoding = 'utf-8') as f:
    print(f.read())

print(f'\n************************************')
# аналогічний код з exception:

file = None
try:
    # Відкриття файлу для читання
    file = open("example.txt", mode = "r", encoding = "utf-8")
    # Операції змістом файлу
    content = file.read()
    print(f"Вміст файлу: {content}")
    file.write('\n New word added')
except Exception as e:  # Вловлювання помилки та збереження її у змінну e
    print(f"Виникла помилка: {e}")
finally:
    # Закриття файлу у блоку finally, щоб гарантувати його виклик навіть якщо виникає помилка
    if file is not None:
        file.close()

print(f'\n************************************')