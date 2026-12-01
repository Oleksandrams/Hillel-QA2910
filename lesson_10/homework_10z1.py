# Завдання 1
#
# Створіть клас Employee, який має атрибути name та salary.
# Далі створіть два класи, Manager та Developer, які успадковуються від Employee.
# Клас Manager повинен мати додатковий атрибут department,
# а клас Developer - атрибут programming_language.
#
# Тепер створіть клас TeamLead, який успадковується як від Manager,
# так і від Developer. Цей клас представляє керівника з команди розробників.
# Клас TeamLead повинен мати всі атрибути як Manager (ім'я, зарплата, відділ),
# а також атрибут team_size, який вказує на кількість розробників у команді,
# якою керує керівник.
#
# Напишіть тест, який перевіряє наявність атрибутів з Manager
# та Developer у класі TeamLead

# Створіть клас Employee, який має атрибути name та salary.
class Employee:
    def __init__(self, name: str, salary: float):
        self.name = name
        self.salary = salary

    def __repr__(self):
        return str(self.__dict__)

# Далі створіть два класи, Manager та Developer, які успадковуються від Employee.
# Клас Manager повинен мати додатковий атрибут department,
# а клас Developer - атрибут programming_language.

class Manager(Employee):
    def __init__(self, name: str, salary: float, department: str):
        Employee.__init__(self, name, salary)
        self.department = department

class Developer(Employee):
    def __init__(self, name: str, salary: float, programming_language: str):
        Employee.__init__(self, name, salary)
        self.programming_language = programming_language

# Тепер створіть клас TeamLead, який успадковується як від Manager,
# так і від Developer. Цей клас представляє керівника з команди розробників.
# Клас TeamLead повинен мати всі атрибути як Manager (ім'я, зарплата, відділ),
# а також атрибут team_size, який вказує на кількість розробників у команді,
# якою керує керівник.

class TeamLead(Manager, Developer):
    def __init__(self, name: str, salary: float, department: str, programming_language: str, team_size: int):
        Manager.__init__(self, name, salary, department)
        Developer.__init__(self, name, salary, programming_language)
        self.team_size = team_size

        # Напишіть тест, який перевіряє наявність атрибутів з Manager
        # та Developer у класі TeamLead

        # Перевірка name
        if not isinstance(name, str) or not name.strip():
            raise ValueError("name must be a non-empty string")

        # Перевірка salary
        if not isinstance(salary, (int, float)):
            raise TypeError("salary must be a number")
        if salary < 0:
            raise ValueError("salary cannot be negative")

        # Перевірка department
        if not isinstance(department, str) or not department.strip():
            raise ValueError("department must be a non-empty string")

        # Перевірка programming_language
        if not isinstance(programming_language, str) or not programming_language.strip():
            raise ValueError("programming_language must be a non-empty string")

        # Перевірка team_size
        if not isinstance(team_size, int):
            raise TypeError("team_size must be an integer")

        if team_size < 0:
            raise ValueError("team_size cannot be negative")

    def __repr__(self):
        return str(self.__dict__)


# Створення об'єкта TeamLead: Positive
team_lead01 = TeamLead(
    name = "Ivan",
    salary = 5000,
    department = "IT",
    programming_language = "Python",
    team_size = 10
)
print(team_lead01)

"""
# Створення об'єкта TeamLead: Negative - name
team_lead02 = TeamLead(
    name = "",
    salary = 5000,
    department = "IT",
    programming_language = "Python",
    team_size = 10
)
print(team_lead02)
"""

"""
# Створення об'єкта TeamLead: Negative - salary
team_lead03 = TeamLead(
    name = "Ivan",
    salary = "5000",
    department = "IT",
    programming_language = "Python",
    team_size = 10
)
print(team_lead03)
"""

"""
# Створення об'єкта TeamLead: Negative - department
team_lead04 = TeamLead(
    name = "Ivan",
    salary = 5000,
    department = 123,
    programming_language = "Python",
    team_size = 10
)
print(team_lead04)
"""

"""
# Створення об'єкта TeamLead: Negative - programming_language
team_lead05 = TeamLead(
    name="Ivan",
    salary=5000,
    department="IT",
    programming_language= None,
    team_size=10
)
print(team_lead05)
"""

"""
# Створення об'єкта TeamLead: Negative - team_size -1
team_lead06 = TeamLead(
    name="Ivan",
    salary=5000,
    department="IT",
    programming_language="Python",
    team_size= -1
)
print(team_lead06)
"""