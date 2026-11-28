# Конструктор екземпляру класа та ініціалізація об'єктів
class Car:
    ENGINE = 'engine'
    color = 'red'
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

# створення конкретного екземпляра класу, тобто об'єкта
my_car = Car('Suzuki', 'vitara')

print(f'Brand: {my_car.brand}')
print(f'Model: {my_car.model}')
print(f'Color: {my_car.color}')
print(f'Engine: {my_car.ENGINE}')
print(f'Car: {my_car}')
print(f'Car.__dict__: {my_car.__dict__}')

# Інкапсуляція та приховання деталей реалізації:
class BankAccount:
    def __init__(self, initial_balance):
        self.__balance = initial_balance  # Прихований атрибут
    def get_balance(self):
        return self.__balance
    def set_balance(self, value):
        # Перевіряємо, чи value є числом (int або float)
        if isinstance(value, (int, float)):
            self.__balance = value
        else:
            raise ValueError("Баланс повинен бути числом")

account = BankAccount(1000)
print(account.get_balance())  # 1000

account.set_balance(1500)
print(account.get_balance())  # 1500
# account.set_balance("дві тисячі")  # Викличе ValueError

# Наслідування та створення ієрархій класів:
class Animal:
    def birth(self):
        print("this animal has births")
    def speak(self):
        print("this animal has speaking")
        pass  # Загальний метод для всіх тварин

class Dog(Animal):
    def speak(self):
        return "Гав!"  # Собака видає свій власний звук

class Cat(Animal):
    def speak(self):
        return "Мяу!"  # Кіт також має свій власний звук

dog = Dog()
cat = Cat()

dog.birth()
print(f'Наслідування: {dog.speak()}')  # "Гав!"
print(f'Наслідування: {cat.speak()}')  # "Мяу!"

#Поліморфізм для обробки об'єктів різних типів однаковим чином:
def make_sound(animal):
    return animal.speak()

dog = Dog()
cat = Cat()

print(f'Поліморфізм: {make_sound(dog)}')  # "Гав!"
print(f'Поліморфізм: {make_sound(cat)}')  # "Мяу!"

# Переваги використання ООП:
# Підвищення читабельності та модульності коду:

# Без ООП
name = "John"
age = 25
print(f"{name} is {age} years old.")

# З ООП
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def get_info(self):
        return f"{self.name} is {self.age} years old."

person1 = Person("Jon", 15)
person2 = Person("Daeneris", 15)
person3 = Person("Tyrion", 30)
person4 = Person("Sansa", 15)
person5 = Person("Arya", 10)
person6 = Person("Jaime", 35)
person7 = Person("Cersei", 35)

print(person1.get_info())
print(person2.get_info())
print(person3.get_info())
print(person4.get_info())
print(person5.get_info())
print(person6.get_info())
print(person7.get_info())

# Зручність у взаємодії з об'єктами та даними:
# Без ООП
radius = 5
area = 3.14 * radius * radius
print(f"Area of the circle: {area}")

# З ООП
class Circle:
    def __init__(self, radius):
        self.radius = radius
    def calculate_area(self):
        return 3.14 * self.radius ** 2

circle = Circle(5)
print(f"Area of the circle: {circle.calculate_area()}")

# Підтримка реального світу та приховання деталей реалізації:
# Без ООП
car_brand = "Toyota"
car_model = "Camry"
car_color = "Blue"

# З ООП
class Car:
    def __init__(self, brand, model, color):
        self.brand = brand
        self.model = model
        self.color = color

my_car2 = Car("Toyota", "Camry", "Blue")

# Визначення та використання атрибутів класу:
# Огляд різних типів атрибутів (змінні та методи)

class Cars:
    speed = 0  # Змінна
    def start_engine(self):  # Метод
        print("Двигун запущено!")

my_car3 = Cars()
my_car3.start_engine()
print(my_car3.speed)

# Використання атрибутів для зберігання та обробки даних:
class User:
    def __init__(self, name):
        self.name = name  # Змінна для зберігання даних

user1 = User("Alice")
print(user1.name)  # Виведе "Alice"

# Змінні та методи класу
# Локальні та глобальні змінні в контексті класу
class Example:
    global_variable = 10  # Глобальна змінна для класу
    def example_method(self):
        local_variable = 5  # Локальна змінна для методу
        print(local_variable)

ex = Example()
ex.example_method()  # Виведе "5"
print(ex.global_variable)  # Виведе "10"

# Створення та виклик методів класу
class Calculator:
    def add(self, x, y):  # Метод додавання
        return x + y

calc = Calculator()
result = calc.add(3, 4)  # Виклик методу додавання
print(result)  # Виведе "7"

# Огляд концепції наслідування:
# Використання ключових слів super та self:
class Vehicle:
    def __init__(self, color):
        self.color = color

class Carr(Vehicle):
    def __init__(self, color, model, wheels):
        super().__init__(color)  # Викликає конструктор батьківського класу
        self.model = model
        self.wheels = wheels

my_car4 = Carr(color="Blue", model="Honda", wheels=4)
print(my_car4.color)  # Виведе "Blue"
print(my_car4.wheels)  # Виведе "4"

# Additional Task 1:

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

class Library:
    def __init__(self):
        self.books = []
    def add_book(self, book):
        self.books.append(book)
    def get_books(self):
        return self.books

library = Library()

book1 = Book("Кобзар", "Тарас Шевченко")
book2 = Book("Птах і фікус", "Юрій Луценко")

library.add_book(book1)
library.add_book(book2)

print(library.get_books())

for book in library.get_books():
    print(book.__dict__)

# Additional Task 2:
# Створіть клас "BankAccount".
# Реалізуйте атрибути, які представляють основну інформацію про рахунок
# (номер рахунку та баланс).
# Доступ до цих атрибутів повинен бути тільки через методи класу.
# Створіть методи для отримання та встановлення цих значень.

class BankAccount:
    def __init__(self, account_number, balance):
        self.account_number = account_number
        self.balance = balance

    def get_account_number(self):
        return self.account_number

    def set_account_number(self, new_account_number):
        if isinstance(new_account_number, int):
            self.account_number = new_account_number
        else:
            raise ValueError("номер рахунку повинен бути числом")

    def get_balance(self):
        return self.balance

    def set_balance(self, new_balance):
        if isinstance(new_balance, (int, float)):
            self.balance = new_balance
        else:
            raise ValueError("Баланс повинен бути числом")

account01 = BankAccount(12345, 4000)
print(account01.get_account_number())
print(account01.get_balance())

account01.set_account_number(67890)
account01.set_balance(4500)
print(account01.get_account_number())
print(account01.get_balance())