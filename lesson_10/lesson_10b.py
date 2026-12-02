# Множинне наслідування

# Приклад 1: Простий приклад множинного наслідування
class Parent1:
    def method1(self):
        print("Виклик методу method1 з Parent1")

class Parent2:
    def method2(self):
        print("Виклик методу method2 з Parent2")

class Child(Parent1, Parent2):  # успадковуємо від обох батьків
    pass

child = Child()
child.method1()  # Виведе: Виклик методу method1 з Parent1
child.method2()  # Виведе: Виклик методу method2 з Parent2


# Приклад 2: Вплив множинного наслідування на області видимості
class Parent1:
    x = 10

class Parent2:
    y = 20

class Child(Parent1, Parent2):
    pass

child = Child()
print(child.x)  # Виведе: 10, змінна x успадкована від Parent1
print(child.y)  # Виведе: 20, змінна y успадкована від Parent2

# Пращури з однаковими змінними чи методами

class Mama:
    common_field = "значення від Mama"

class Dad:
    common_field = "значення від Dad"

class Parent(Mama, Dad):
    pass

class Child(Parent):
    def access_common_field(self):
        common_field_from_mama = Mama.common_field  # Звертаємося до класу Mama
        common_field_from_dad = Dad.common_field  # Звертаємося до класу Dad
        print("Значення common_field з Mama:", common_field_from_mama)
        print("Значення common_field з Dad:", common_field_from_dad)

child = Child()
child.access_common_field()

# Ромбовидне наслідування

class Animal:
    def __init__(self, name):
        self.name = name
    def sound(self):
        pass  # Абстрактний метод

class Mammal(Animal):
    def __init__(self, name, num_legs):
        Animal.__init__(self, name)
        self.num_legs = num_legs

class Bird(Animal):
    def __init__(self, name, wingspan):
        Animal.__init__(self, name)
        self.wingspan = wingspan

class Bat(Mammal, Bird):  # Ромбовидне наслідування
    def __init__(self, name, num_legs, wingspan):
        Mammal.__init__(self, name, num_legs)
        Bird.__init__(self, name, wingspan)
    def sound(self):
        return "Squeak"  # Звук кажана

bat = Bat("Bat", 4, 2)
print(bat.name)
print(bat.num_legs)
print(bat.wingspan)     
print(bat.sound())