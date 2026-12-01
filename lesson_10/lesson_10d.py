# Приклад демонстрації областей видимості змінних
x = "глобальна змінна"

def func():
    x = "локальна змінна"
    print("Змінна x всередині функції:", x)

func()
print("Змінна x зовні функції:", x)

# Приклад практичних вправ з множинним наслідуванням
class Animal:
    def make_sound(self):
        pass

class Dog(Animal):
    def make_sound(self):
        print("Гав")

class Cat(Animal):
    def make_sound(self):
        print("Мяу")

class DogCat(Dog, Cat):
    pass

pet = DogCat()
pet.make_sound()  # Виведе: Гав

# Приклад вправ на створення абстрактних класів
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Square(Shape):
    def __init__(self, side_length):
        self.side_length = side_length
    def area(self):
        return self.side_length ** 2

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return 3.14 * self.radius ** 2

square = Square(5)
print("Площа квадрата:", square.area())  # Виведе: Площа квадрата: 25

circle = Circle(3)
print("Площа кола:", circle.area())  # Виведе: Площа кола: 28.26

