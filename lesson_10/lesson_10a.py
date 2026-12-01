# Область видимості змінних в Python
# Локальні, глобальні та нелокальні області видимості

# Приклад локальної області видимості змінна x:
def example_function():
    x = 10 # Локальна змінна
    print(x)

example_function()  # Виведе: 10
# print(x)  # Помилка: NameError: name 'x' is not defined, змінна x недоступна ззовні функції

# Приклад глобальної області видимості змінна y:
y = 20
def another_function():
    print(y) # Має доступ до глобальної змінної

another_function()  # Виведе: 20
print(y)

# Приклад нелокальної області видимості змінна z:
def outer_function():
    z = 30
    def inner_function():
        print(z)  # Звертається до змінної з більш високого рівня
    inner_function()

outer_function()  # Виведе: 30
# print(z) # Помилка: NameError: name 'z' is not defined

# Вбудована область видимості (Built-in scope):
print(len("Hello"))  # Вбудована функція та метод

