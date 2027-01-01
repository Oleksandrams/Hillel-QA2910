# Завдання 2:
#
# Провалідуйте, чи усі файли у папці ideas_for_test/work_with_json є валідними json.
# результат для невалідного файлу виведіть через логер на рівні еррор
# у файл json__<your_second_name>.log

import json
import logging

# Налаштування конфігурації логування.
logging.basicConfig(
    filename='json__Chemerys.log',
    level=logging.ERROR,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

file1 = "localizations_en.json"
file2 = "localizations_ru.json"
file3 = "login.json"

for file in [file1, file2, file3]:
    try:
        with open(file, 'r') as f:
            data = json.load(f)
            print(f'{file} > {data}')
    except json.JSONDecodeError as e:
        print(f'{file} > Помилка розбору JSON:", {e}')
        logging.error(f'{file} > Помилка розбору JSON: {e}')


