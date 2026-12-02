# Ромбовидне наслідування
from faker import Faker


class Animal:
    def __init__(self, name, color, **kwargs):
        self.name = name
        self.color = color
        super().__init__(**kwargs)
    def make_sound(self):
        return "Rrrrrrrrrrrrrrr!"

class Dog(Animal):
    def __init__(self, is_alive, **kwargs):
        self.is_alive = is_alive
        super().__init__(**kwargs)
    def make_sound(self):
        return "Woof!"

class Cat(Animal):
    def __init__(self, has_tail, **kwargs):
        self.has_tail = has_tail
        super().__init__(**kwargs)
    def make_sound(self):
        return "Meow!"

class CatDog(Dog, Cat):
    def __init__(self, age, **kwargs):
        self.age = age
        super().__init__(**kwargs)
    def sound1(self):
        print(Dog.make_sound(self))
    def sound2(self):
        print(Cat.make_sound(self))
    def sound3(self):
        print(Animal.make_sound(self))

print(CatDog.__mro__)

cat_dog = CatDog(name="Cado", color="blue", is_alive=True, has_tail=True, age=10)
print(cat_dog.age)
cat_dog.sound1()
cat_dog.sound2()
cat_dog.sound3()

# Модифікатори Доступу
# У Python є три основні модифікатори доступу:
#
# Public (За замовчуванням): Атрибути та методи, які доступні з будь-якого місця.
# Не потрібно вказувати модифікатор доступу.

# Private (Приватний): Атрибути та методи, які доступні тільки всередині класу.
# Вказуються подвійним підкресленням перед ім'ям (наприклад, __attribute).

# Protected (Захищений): Атрибути та методи, які доступні всередині класу
# та його підкласів. Вказуються одним підкресленням перед ім'ям
# (наприклад, _attribute).
