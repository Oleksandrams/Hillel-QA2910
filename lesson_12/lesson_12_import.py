import pathlib
import sys

from lesson_12 import SOME_VALUE, fn_1, fn_2

print(SOME_VALUE)

v1 = 'hello '
v2 = 'world!'
v3 = fn_1(v1, v2)
print(v3)

n1 = 5
n2 = 6
n3 = fn_2(n1, n2)
print(n3)

with open(r'C:\Users\User\PycharmProjects\test_file.txt') as file:
    print(file.read())


f1 = sys.path
print(f1)

f1.append(r'C:\Users\User\PycharmProjects\test_file.txt')
print(f1)

f2 = str(pathlib.Path(__file__))
print(f2)

f3 = str(pathlib.Path(__file__).parent.absolute())
print(f3)

with open(file=f'{str(pathlib.Path(__file__).parent.absolute())}\\test_file.txt') as file2:
    print(file2.read())

CONST_PATH = str(pathlib.Path(__file__).parent)
print(CONST_PATH)

with open(file=f'{CONST_PATH}\\test_file.txt') as file3:
    print(file3.read())