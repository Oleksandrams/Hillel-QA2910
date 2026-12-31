"""
Напишіть функцію capitalize_text, яка приймає рядок тексту і повертає цей же текст,
 але з першою великою і іншими маленькими літерами для кожного слова.

Вхідні дані: good Bad UGLY
Вихідні: Good Bad Ugly
"""
text_1: str = "good Bad UGLY"
text_2: str = "Good Bad Ugly"
text_3: str = "Good, Bad, Ugly."

def capitalize_text(text):
    return text.capitalize()

print(capitalize_text(text_1))
print(capitalize_text(text_2))

"""
Напишіть тести для перевірки роботу функції на різних вхідних текстах.

1. Створіть функцію word_count, яка приймає рядок тексту і повертає кількість слів у цьому тексті.
Вважайте словами будь-яку послідовність символів, розділених пробілом.
Напишіть тести для перевірки роботу функції на різних вхідних текстах.
"""

def word_count(text):
    if text != "":
         return len(text.strip().split(" "))
    else:
        raise ValueError("String cannot be empty")

print(f'Task 1a: {word_count(text_1)}')
print(f'Task 1b: {word_count(text_2)}')
print(f'Task 1c: {word_count(text_3)}')
print(f'Task 1d: {word_count("     Good Bad Ugly     ")}')
print(f'Task 1e: {word_count("Good")}')
print(f'Task 1e: {word_count("12313 &^(&*&)(*__()_*&*(& ^&*^_+==0(_n (*)")}')
# print(f'Task 1g: {word_count("")}')

"""
2. Напишіть функцію concatenate_strings, яка приймає список стрінгових значень
і об'єднує їх у один рядок через вказаний символ.
Напишіть тести для перевірки роботу функції на різних вхідних текстах.
"""

def concatenate_strings(test_list: list):
    new_string = ""
    for item in test_list:
        if not isinstance(item, str):
            item = str(item)
        new_string += item + "-&-"
    return new_string

test_list = [text_1, 2, text_2, 4, text_3, 6, True, 7, False, 8, None, 9]

print(f'Task 2: {concatenate_strings(test_list)}')

"""
3. Напишіть функцію на виклик вбудованих строкових методів,
такі як upper(), lower(), startswith(), endswith(),
і визначте їхню правильність роботи на різних вхідних даних.
Напишіть короткі тести для кожного з цих методів.
"""

def string_methods(text, start, end):
    if not isinstance(text, str):
        raise TypeError("Value should be String.")
    if not isinstance(start, str):
        raise TypeError("Value should be String.")
    if not isinstance(end, str):
        raise TypeError("Value should be String.")
    else:
        a = text.upper()
        b = text.lower()
        c = text.startswith(start)
        d = text.endswith(end)
    return (
        f'upper() result: {a}; '
        f'lower() result: {b}; '
        f'startswith({start}) result: {c}; '
        f'endswith({end}) result: {d}'
    )

print(f"Task 3a: {text_1}: {string_methods(text_1, 'good', '.')}")
print(f"Task 3b: {text_2}: {string_methods(text_2, 'good', '.')}")
print(f"Task 3c: {text_3}: {string_methods(text_3, 'good', '.')}")

"""
4. Розробіть функцію is_palindrome, яка приймає рядок і повертає True,
якщо рядок є паліндромом (читається однаково зліва направо і справа наліво)
та False в іншому випадку.
Напишіть тести для перевірки роботу функції на різних вхідних текстах.
"""

def is_palindrome(text):
    text = str(text).lower()
    words = text.split()
    return words == words[::-1] if len(words) > 1 else text == text[::-1]

print(f"Task 4a: Is this a palindrome? 'level': {is_palindrome('level')}")
print(f"Task 4b: Is this a palindrome? 'GOOD   bad  good': {is_palindrome('GOOD   bad  good')}")
print(f"Task 4c: Is this a palindrome? '1 2 3 2 1': {is_palindrome('1 2 3 2 1')}")
print(f"Task 4d: Is this a palindrome? 12321: {is_palindrome(12321)}")
print(f"Task 4e: Is this a palindrome? {text_1}: {is_palindrome({text_1})}")

"""
5. Словник містить дані про зріст і стать кожної з n=10 осіб. 
Скласти функцію., яка визначає середній зріст чоловіків. 
Напишіть тести для перевірки роботи функції на різних вхідних даних.
"""

test_dict_1 = {
    'person1': {'gender': 'Male', 'height': 175},
    'person2': {'gender': 'Female', 'height': 160},
    'person3': {'gender': 'Male', 'height': 180},
    'person4': {'gender': 'Female', 'height': 165},
    'person5': {'gender': 'Male', 'height': 185},
    'person6': {'gender': 'Female', 'height': 170},
    'person7': {'gender': 'Male', 'height': 190},
    'person8': {'gender': 'Female', 'height': 175},
    'person9': {'gender': 'Male', 'height': 200},
    'person10': {'gender': 'Female', 'height': 180},
}

test_dict_2 = {
    'person2': {'gender': 'Female', 'height': 160},
    'person4': {'gender': 'Female', 'height': 165},
    'person6': {'gender': 'Female', 'height': 170},
    'person8': {'gender': 'Female', 'height': 175},
    'person10': {'gender': 'Female', 'height': 180},
}

def male_height(test_dict: dict):
    heights = [
        value['height']
        for value in test_dict.values()
        if value['gender'] == 'Male'
    ]

    if len(heights) > 1:
        return sum(heights) / len(heights)
    else:
        return f'This is female dictionary.'

print(f'Task 5a: Average male height in cm: {male_height(test_dict_1)}')
print(f'Task 5b: Average male height in cm: {male_height(test_dict_2)}')

"""
6. Список містить словники - дані про ціну і тираж кожного з журналів. 
Скласти програму, яка визначає середню вартість журналів, 
тираж яких більше 10 000 примірників.
"""

magazine = [
	{"name": "Space", "volume": 20000, "price": 12.45},
	{"name": "SeaSide", "volume": 5000, "price": 10.45},
	{"name": "Fortune", "volume": 10000, "price": 17.99},
	{"name": "Vouge", "volume": 25000, "price": 7.68},
]

def average_price(magazine: list):
    total_price = 0
    total_volume = 0

    for item in magazine:
        if item['volume'] > 10000:
            total_price += item['price'] * item['volume']
            total_volume += item['volume']

    return total_price / total_volume if total_volume else 0

print(f'Task 6a: Average magazine price with volume > 10000 is: {average_price(magazine):.2f} $')

"""
7. Задано дані (список списків) про багаж (кількість речей і загальна вага багажу) пасажирів. 
Скласти функцію, яка повертає тапл де міститься: 
а) кількість пасажирів, які мають більше двох речей; 
б) чи є хоч один пасажир, багаж якого складається з однієї речі вагою менше 25 кг; 
в) число пасажирів, кількість речей яких перевершує середнє число речей всіх пасажирів.
"""

baggage = [
    {'number_of_items': 4, 'total_weight': 30},
    {'number_of_items': 3, 'total_weight': 20},
    {'number_of_items': 3, 'total_weight': 15},
    {'number_of_items': 3, 'total_weight': 45},
    {'number_of_items': 2, 'total_weight': 58},
]

def baggage_info(baggage: list):
    # а) кількість пасажирів, які мають більше двох речей;
    more_than_two = sum(
        1 for item in baggage if item['number_of_items'] > 2
    )

    # б) чи є хоч один пасажир, багаж якого складається з однієї речі вагою менше 25 кг;
    one_item_under_25 = any(
        item['number_of_items'] == 1 and item['total_weight'] < 25
        for item in baggage
    )

    # в) число пасажирів, кількість речей яких перевершує середнє число речей всіх пасажирів.
    average_items = (
        sum(item['number_of_items'] for item in baggage) / len(baggage)
        if baggage else 0
    )

    above_average = sum(
        1 for item in baggage
        if item['number_of_items'] > average_items
    )

    return more_than_two, one_item_under_25, above_average


print(f'Task 7a: {baggage_info(baggage)}')
