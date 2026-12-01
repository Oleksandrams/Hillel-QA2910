# TRAIN task:
# Поїзд складається з вагонів, перший вагон = локомотив
# У поїзда може бути тільки один локомотив.
# Локомотив не може перевозити пасажирів.
# Кожен звичайний вагон може перевозити не більше 10 пасажирів.
from faker import Faker
fake = Faker()

import random

class Passenger:
    def __init__(self, item_id: int, name: str, gender: str):
        self.item_id = item_id
        self.name = name
        self.gender = gender

    # def __repr__(self):
        # return f"item_id={self.item_id}, name={self.name}, gender=(self.gender)"

    def __repr__(self):
        return str(self.__dict__)

# passenger1 = Passenger("P1", fake.name())
# print(passenger1)

class Wagon:
    def __init__(self, is_locomotive: bool = False):
        self.is_locomotive = is_locomotive
        self.passengers: list[Passenger] = []

    def add_passenger(self, item_id: int, name: str, gender: str):
        if self.is_locomotive:
            raise ValueError("locomotive cannot have passengers")
        if len(self.passengers) >=10:
            raise ValueError("wagon cannot have more than 10 passengers")
        self.passengers.append(Passenger(item_id, name, gender))

    def __repr__(self):
        if self.is_locomotive:
            return f"is_locomotive=True"
        return f"Wagon({self.passengers})"

# wagon1 = Wagon(True)
# print(wagon1)

# wagon2 = Wagon(False)
# print(wagon2)

#for i in range(1, 6): wagon2.add_passenger(i, fake.name())
#print(wagon2)

class Train:
    def __init__(self):
        self.__train: list[Wagon] = [Wagon(is_locomotive=True),]

    def add_wagon(self, wagon: Wagon):
        if wagon.is_locomotive:
            raise ValueError("locomotive can be only one")
        self.__train.append(wagon)

    @property
    def train(self):
        return self.__train

    def __repr__(self):
        return f"Train({self.__train})"

# Створення поїзда
train01 = Train()
print(f'train01: {train01}')
print(train01.train[0].is_locomotive)

# Створення вагонів
wagon01 = Wagon()
wagon02 = Wagon()
wagon03 = Wagon(True)

# Заповнення першого вагона
for i in range(1, 6):
    if random.random() > 0.5:
        wagon01.add_passenger(item_id = i, name = fake.name_male(), gender = 'male')
    else:
        wagon01.add_passenger(item_id=i, name=fake.name_female(), gender='female')

for passenger in wagon01.passengers:
    if passenger.gender == 'male':
        continue
    else:
        print(f'Female: {passenger.name}')

# Заповнення другого вагона
for i in range(6, 11):
    if random.random() > 0.5:
        wagon02.add_passenger(item_id=i, name=fake.name_male(), gender='male')
    else:
        wagon02.add_passenger(item_id=i, name=fake.name_female(), gender='female')

# for i in range(11, 13):
    # wagon03.add_passenger(i, fake.name())

# Додавання вагонів до поїзда і вивід поїзда
train01.add_wagon(wagon01)
print(f'\n train01 with added wagon01: {train01}')

# Додавання вагонів до поїзда і вивід поїзда
train01.add_wagon(wagon02)
print(f'\n train01 with added wagon02: {train01}')

# train01.add_wagon(wagon03)

print(f'\n {train01.train}')

