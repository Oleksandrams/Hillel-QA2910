# Завдання 2
#
# Створіть абстрактний клас "Фігура" з абстрактними методами для отримання площі
# та периметру. Наслідуйте від нього декілька (> 2) інших фігур,
# та реалізуйте математично вірні для них методи для площі та периметру.
# Властивості по типу “довжина сторони” й т.д. повинні бути приватними,
# та ініціалізуватись через конструктор.
# Створіть Декілька різних об’єктів фігур, та у циклі порахуйте
# та виведіть в консоль площу та периметр кожної.

# У Python є три основні модифікатори доступу:
# Public (За замовчуванням): attribute
# Private (Приватний): __attribute
# Protected (Захищений): _attribute

from abc import ABC, abstractmethod
from math import pi

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
    @abstractmethod
    def perimeter(self):
        pass

class Square(Shape):
    def __init__(self, side_length):
        self.__side_length = side_length
    def area(self):
        return self.__side_length ** 2
    def perimeter(self):
        return self.__side_length * 4

class Circle(Shape):
    def __init__(self, radius):
        self.__radius = radius
    def area(self):
        return pi * self.__radius ** 2
    def perimeter(self):
        return 2 * pi * self.__radius

class Rectangle(Shape):
    def __init__(self, width, height):
        self.__width = width
        self.__height = height
    def area(self):
        return self.__width * self.__height
    def perimeter(self):
        return 2 * (self.__width + self.__height)

# Створіть Декілька різних об’єктів фігур, та у циклі порахуйте
# та виведіть в консоль площу та периметр кожної.

shapes = [
    Square(3),
    Circle(3),
    Rectangle(4, 5)
]

for shape in shapes:
    print(f"shape: {shape.__class__.__name__}")
    print(f"Area: {shape.area():.2f}")
    print(f"Perimeter: {shape.perimeter():.2f}")
    print("-" * 25)

