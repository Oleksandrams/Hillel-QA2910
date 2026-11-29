# Огляд етапів життєвого циклу класу та об'єкта
# Створення (Initialization)
# Конструктор (Constructor)

class Car:
    def __init__(self, make, model):
        self.make = make
        self.model = model
    def __del__(self):  # Деструктор (Destructor)
        print(f"The {self.make} {self.model} object has been destroyed.")

# Створення об'єкта та автоматичний виклик конструктора
my_car = Car("Toyota", "Camry")

# Використання (Utilization)
# Використання об'єкта та доступ до його атрибутів
print(my_car.__dict__)
print(my_car.make)  # Виведе: Toyota
print(my_car.model) # Виведе: Camry

# Знищення (Destruction)
# Знищення об'єкта та автоматичний виклик деструктора
del my_car

# Поглиблене вивчення конкретних магічних методів:
# __init__: Конструктор об’єкту класу

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

# Створення об'єкта та автоматичний виклик конструктора
person = Person("John", 25)

# __str__: Представлення об'єкта у вигляді рядка

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        return f"Book: {self.title} by {self.author}"

# Виведення об'єкта у вигляді рядка
book = Book("The Great Gatsby", "F. Scott Fitzgerald")
print(book)  # Виведе: Book: The Great Gatsby by F. Scott Fitzgerald

# __len__: Визначення довжини об'єкта

class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def __len__(self):
        return len(self.items)

# Використання методу та автоматичний виклик __len__
stack = Stack()
stack.push(1)
stack.push(2)
print(len(stack))  # Виведе: 2

# Використання функції setattr :

class Person:
    pass
# Створюємо екземпляр класу Person
person = Person()
# Використовуємо setattr для встановлення атрибутів
setattr(person, 'name', 'Alice')
setattr(person, 'age', 30)
# Перевіряємо встановлені значення
print(f'Name: {person.name}')  # Виведе: Name: Alice
print(f'Age: {person.age}')    # Виведе: Age: 30

# Розглянемо простий приклад використання __setattr__
# для контролю встановлення атрибутів в класі Person.
class Person:
    def __setattr__(self, name, value):
        print(f"Setting {name} to {value}")
        super().__setattr__(name, value)

# Створюємо екземпляр класу Person
person = Person()

# Встановлюємо атрибути
person.name = 'Alice'
person.age = 30

# Перевіряємо встановлені значення
print(f'Name: {person.name}')  # Виведе: Name: Alice
print(f'Age: {person.age}')    # Виведе: Age: 30

# Інкапсуляція та Модифікатори Доступу в Python
# Public (За замовчуванням): Атрибути та методи, які доступні з будь-якого місця.
# Не потрібно вказувати модифікатор доступу.
# Private (Приватний): Атрибути та методи, які доступні тільки всередині класу.
# Вказуються подвійним підкресленням перед ім'ям (наприклад, __attribute).
# Protected (Захищений): Атрибути та методи, які доступні всередині класу
# та його підкласів. Вказуються одним підкресленням перед ім'ям
# (наприклад, _attribute).

class Car:
    def __init__(self, make, model):
        self.make = make          # Public attribute
        self._model = model        # Protected attribute
        self.__year = 2022         # Private attribute
    def display_model(self):
        print(f"Model: {self._model}")
    def update_year(self, new_year):
        self.__year = new_year

# Створення об'єкта та використання атрибутів та методів
my_car = Car("Toyota", "Camry")
print(my_car.make)              # Public attribute, виведе: Toyota
my_car.display_model()          # Protected method, виведе: Model: Camry
my_car.update_year(2023)        # Private attribute update

# Поліморфізм у Python: Роль та Рівні Реалізації
# Поліморфізм на рівні класів

class Dog:
    def make_sound(self):
        return "Woof!"

class Cat:
    def make_sound(self):
        return "Meow!"

# Використання поліморфізму
animals = [Dog(), Cat()]

for animal in animals:
    print(animal.make_sound())
# Виведе:
# Woof!
# Meow!

# Поліморфізм на рівні об'єктів

class Animal:
    def __init__(self, name):
        self.name = name

    def make_sound(self):
        pass

class Dog(Animal):
    def make_sound(self):
        return "Woof!"

class Cat(Animal):
    def make_sound(self):
        return "Meow!"

# Використання поліморфізму
animals = [Dog("Buddy"), Cat("Whiskers")]

for animal in animals:
    print(f"{animal.name} says: {animal.make_sound()}")
# Виведе:
# Buddy says: Woof!
# Whiskers says: Meow!

# Використання поліморфізму при наслідуванні

class Animal:
    def make_sound(self):
        pass

class Dog(Animal):
    def make_sound(self):
        return "Woof!"

class Cat(Animal):
    def make_sound(self):
        return "Meow!"

# Використання поліморфізму через наслідування
animals = [Dog(), Cat()]

for animal in animals:
    print(animal.make_sound())
# Виведе:
# Woof!
# Meow!


# Additional Task 1:
# Напишіть функцію calculate_volume, яка приймає об'єкт будь-якого класу,
# який має метод volume.
# Функція повинна викликати метод volume для обчислення об'єму
# та повертати результат.

class Sphere:
    def __init__(self, radius):
        self.radius = radius

    def volume(self):
        return (4/3) * 3.14 * self.radius**3

class Cube:
    def __init__(self, side_length):
        self.side_length = side_length

    def volume(self):
        return self.side_length**3

class Cylinder:
    def __init__(self, radius, height):
        self.radius = radius
        self.height = height

    def volume(self):
        return 3.14 * self.radius**2 * self.height

def calculate_volume(obj):
    return obj.volume() # ПОЛІМОРФІЗМ


sphere = Sphere(155)
cube = Cube(48.2)
cylinder = Cylinder(12, 15)

print(calculate_volume(sphere))
print(calculate_volume(cube))
print(calculate_volume(cylinder))


# Additional Task 2:
# Створіть клас Person з атрибутами name та age.
# Реалізуйте магічний метод __str__, щоб можна було вивести об'єкт
# у форматі “name=yourName, age=yourAge”.

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"name = {self.name}, age = {self.age}"

person01 = Person("Maria", 25)
print(person01)

# Homework - simplified:

class Rhombus:
    def __init__(self, a, angle_a):
        self.a = a
        self.angle_a = angle_a
        self.angle_b = None

    def __setattr__(self, name, value):
        if name == "angle_a":
            super().__setattr__("angle_b", 180 - value)
        super().__setattr__(name, value)

    def __str__(self):
        return (
            f"Rhombus(a={self.a}, "
            f"angle_a={self.angle_a}, "
            f"angle_b={self.angle_b})"
        )

romb_01 = Rhombus(10, 60)
print(romb_01)

romb_01.a = 25
romb_01.angle_a = 70
print(romb_01)