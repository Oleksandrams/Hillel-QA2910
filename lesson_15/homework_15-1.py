# Завдання 1:

# Візьміть два файли з теки ideas_for_test/work_with_csv
# порівняйте на наявність дублікатів і приберіть їх.
# Результат запишіть у файл result_<your_second_name>.csv

import csv

file1 = "r-m-c.csv"
file2 = "rmc.csv"
file3 = "result_Chemerys.csv"

my_set = set() # У set всі елементи є унікальними, тобто в множині не може бути двох однакових значень
all_rows = 0

for file in [file1, file2]:
    with open(file, "r", encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        for row in reader:
            # print(', '.join(row))
            my_set.add(tuple(row))
            all_rows += 1

print(f'all_rows: {all_rows}')

with open(file3, "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(my_set)

unique_rows = 0

with open(file3, "r", encoding="utf-8", newline="") as f:
    reader = csv.reader(f)
    for row in reader:
        unique_rows += 1

print(f'unique_rows: {unique_rows}')