from pathlib import Path

print(Path.home())

# Створення об'єкта Path
path = Path('/path/to/directory')

# Список директорій:

# Шлях до батьківської директорії
# parent_dir = Path('/path/to/parent/directory')
parent_dirhome = Path.home()
print(f'parent_dirhome: {parent_dirhome}')
parent_dir = Path('C:/Users/User/PycharmProjects/Hillel-QA2910/lesson_15')
print(f'parent_dir: {parent_dir}')

# Отримання списку директорій
directories = [d for d in parent_dir.iterdir() if d.is_dir()]

# Виведення списку директорій
print("Список директорій:")
for directory in directories:
    print(directory)

# Список всіх файлів:
# Отримання списку всіх файлів
files = [f for f in parent_dir.iterdir() if f.is_file()]

# Виведення списку всіх файлів
print("Список всіх файлів:")
for file in files:
    print(file)

# Список файлів з певним розширенням:

# Отримання списку файлів з певним розширенням (наприклад, ".py")
extension = '.py'
files_with_extension = [f for f in files if f.suffix == extension]

# Виведення списку файлів з певним розширенням
print(f"Список файлів з розширенням '{extension}':")
for file in files_with_extension:
    print(file)

# Перевірка існування шляху:
path = Path('C:/Users/User/PycharmProjects/Hillel-QA2910/lesson_15/lesson')
print(f'path.exists(): {path.exists()}')

# Перевірка, чи є це каталог
print(f'path.is_dir(): {path.is_dir()}')

# Перевірка, чи є це файл
print(f'path.is_file(): {path.is_file()}')

# Отримання імені файлу або каталогу
print(f'path.name: {path.name}')

# Отримання розширення файлу або каталогу
print(f'path.suffix: {path.suffix}')

# Отримання батьківського каталогу
print(f'path.parent: {path.parent}')

# Об'єднання шляхів
new_path = path / 'new_directory'
print(f'new_path: {new_path}')

# Читання вмісту каталогу
for item in path.iterdir():
    print(item)

# Поточна робоча директорія
current_directory = Path.cwd()
print(f'current_directory: {current_directory}')

# Отримання домашньої директорії користувача:
home_directory = Path.home()
print("Домашня директорія користувача:", home_directory)