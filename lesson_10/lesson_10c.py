# Абстракція у Python
# Абстрактний клас в Python - це клас, який не може бути створений самостійно,
# а лише використовується для спадкування і надає базовий набір методів.

# Створення Абстрактних Класів та Методів на Прикладі Тварин

from abc import ABC, abstractmethod

# Абстрактний клас тварини
class Animal(ABC):
    def __init__(self, name):
        self.name = name
    @abstractmethod
    def make_sound(self):
        pass

# Клас собаки, що успадковує абстрактний клас Animal
class Dog(Animal):
    def make_sound(self):
        return "Woof!"

# Клас кота, що успадковує абстрактний клас Animal
class Cat(Animal):
    def make_sound(self):
        return "Meow!"

# Використання Абстракції для Збільшення Зрозумілості Коду
# Функція, що використовує абстракцію та поліморфізм абстрактного класу Animal

def introduce(animal):
    print(f"My name is {animal.name} and I say {animal.make_sound()}")

# Використання абстракції для об'єктів різних класів
dog = Dog("Buddy")
cat = Cat("Whiskers")

introduce(dog)  # Виведе: My name is Buddy and I say Woof!
introduce(cat)  # Виведе: My name is Whiskers and I say Meow!

# Абстракція та Розширення Коду на Прикладі Тварин

# Додавання нового класу, який успадковує Animal
class Bird(Animal):
    def make_sound(self):
        return "Tweet!"

# Розширення функції використання абстракції
bird = Bird("Sparrow")
introduce(bird)  # Виведе: My name is Sparrow and I say Tweet!

# Абстрактні класи в тестуванні

from abc import ABC, abstractmethod

class TestABC(ABC):
    @abstractmethod
    def setup(self):
        """Метод для підготовки до тесту."""
        pass

    @abstractmethod
    def test(self):
        """Метод для виконання тесту."""
        pass

    @abstractmethod
    def teardown(self):
        """Метод для очищення після тесту."""
        pass

class RealTest(TestABC):
    def setup(self):
        print("Підготовка до тесту прикладу")

    def test(self):
        print("Виконання тесту прикладу")

    def teardown(self):
        print("Очищення після тесту прикладу")


