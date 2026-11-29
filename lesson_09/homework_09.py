#Створіть клас геометричної фігури "Ромб".
# Клас повинен мати наступні атрибути:

# сторона_а (довжина сторони a).
# кут_а (кут між сторонами a і b).
# кут_б (суміжний з кутом кут_а).

# Необхідно реалізувати наступні вимоги:

# Значення сторони сторона_а повинно бути більше 0.
# Кути кут_а та кут_б повинні задовольняти умову: кут_а + кут_б = 180
# Протилежні кути ромба завжди рівні, тому при заданому значенні кут_а, значення кут_б обчислюється автоматично.
# Для встановлення значень атрибутів використовуйте метод __setattr__.

from math import sin, radians

class Rhombus:
    def __init__(self, a, angle_a): # __init__: Конструктор об’єкту класу
        self.a = a
        self.angle_a = angle_a
        self._angle_b = None

    def __setattr__(self, name, value): #Функція setattr є потужним інструментом в Python, що дозволяє динамічно змінювати або встановлювати значення атрибутів об'єктів.

        # Перевірка типу даних
        if name in ("a", "angle_a") and not isinstance(value, (int, float)):
            raise ValueError(f"Значення {name} повинно бути числом")

        # Перевірка сторони ромба
        if name == "a":
            if value <= 0:
                raise ValueError("Значення сторони_а повинно бути > 0")

        # Перевірка кута та автоматичне обчислення angle_b
        elif name == "angle_a":
            if value <= 0 or value >= 180:
                raise ValueError("Кут повинен бути в межах від 0 до 180 градусів")
            super().__setattr__("angle_b", 180 - value)

        # Запис атрибута
        super().__setattr__(name, value)

    def area(self):
        return self.a ** 2 * sin(radians(self.angle_a))

    # __str__: Представлення об'єкта у вигляді рядка
    def __str__(self):
        return (
            f'Rhombus(a={self.a}, '
            f'angle_a={self.angle_a}, '
            f'angle_b={self.angle_b})'
        )


romb_01 = Rhombus(10, 60)
print(romb_01)
print(f'Area: {romb_01.area()}')

romb_01.a = 25
romb_01.angle_a = 70
print(romb_01)
print(f'Area: {romb_01.area()}')







