# Завдання 3:
#
# Для файла ideas_for_test/work_with_xml/groups.xml створіть функцію пошуку
# по group/number і повернення значення timingExbytes/incoming
# результат виведіть у консоль через логер на рівні інфо

import xml.etree.ElementTree as ET
import logging

# Налаштування конфігурації логування.
logging.basicConfig(
    # filename='xml__Chemerys.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# Завантаження XML-файлу
tree = ET.parse('groups.xml')
root = tree.getroot()

def find_group(number):
    for group in root.findall('group'):
        group_number = group.find('number')

        if group_number is not None and group_number.text == str(number):
            print(f'group_number.text: {group_number.text}')
            incoming = group.find('timingExbytes/incoming')

            if incoming is not None:
                logging.info(f"Group {number}: incoming = {incoming.text}")
                return incoming.text

            logging.info(f"Group {number}: incoming не знайдено")
            return None

    logging.info(f"Group {number}: групу не знайдено")
    return None


find_group(0)
find_group(1)
find_group(2)
find_group(4)
find_group(5)
