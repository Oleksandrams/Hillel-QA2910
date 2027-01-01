# Читання з файлу:
with open('example.txt', 'r') as f:
    content = f.read()
    print(content)

# Запис у файл (перезаписування нового вмісту замість попереднього):
with open('example.txt', 'w') as f:
    f.write('Hello World!')

# Додавання вмісту у файл:
with open('example.txt', 'a') as f:
    f.write('\\nAppending new content!')

# Читання з файлу з певним кодуванням:
with open('example.txt', 'r', encoding='utf-8') as f:
    content = f.read()
    print(f'content: {content}')

# Запис у файл з певним кодуванням:
with open('example.txt', 'w', encoding='utf-8') as f:
    f.write('Hello, World!')