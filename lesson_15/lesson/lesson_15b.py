from pathlib import Path

# Вказуємо шлях до нової директорії
new_directory = Path("/lesson_15/directoryB")

# Створюємо нову директорію
# new_directory.mkdir()

# Створюємо нову директорію зі зазначеними параметрами
new_directory.mkdir(mode=0o777, parents=False, exist_ok=True)

print("Директорія створена успішно!")