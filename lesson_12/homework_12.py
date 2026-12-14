# Оберіть від 3 до 5 різних домашніх завдань
# перетворюєте їх у функції (якщо це потрібно)
# створіть в папці файл homeworks.py куди вставте ваші функції з дз
# та покрийте їх не менш ніж 10 тестами (це загальна к-сть на все ДЗ).

import unittest
from assertpy import assert_that
from lesson_12.homework_function_source import (
    Employee,
    Manager,
    Developer,
    TeamLead,
)

class TestTeamLead(unittest.TestCase):

    def setUp(self):
        self.teamlead = TeamLead(
            name = "John", # name = "",
            salary = 5000, # salary = "5000", salary = -100
            department = "IT", # department = ""
            programming_language = "Python", # programming_language = ""
            team_size = 10 # team_size = "10", team_size = -1
        )

    def test_teamlead_attributes_exist(self):
        assert hasattr(self.teamlead, "name")
        assert hasattr(self.teamlead, "salary")
        assert hasattr(self.teamlead, "department")
        assert hasattr(self.teamlead, "programming_language")
        assert hasattr(self.teamlead, "team_size")

    def test_teamlead_is_employee(self):
        self.assertIsInstance(self.teamlead, Employee)

    def test_teamlead_is_manager(self):
        self.assertIsInstance(self.teamlead, Manager)

    def test_teamlead_is_developer(self):
        self.assertIsInstance(self.teamlead, Developer)

    def test_invalid_name(self):
        with self.assertRaises(ValueError) as context:
            TeamLead("",5000,"IT","Python",10)

        self.assertEqual(
            str(context.exception),
            "name must be a non-empty string"
        )

    def test_invalid_salary_type(self):
        with self.assertRaises(TypeError) as context:
            TeamLead("John","5000","IT","Python",10)

        self.assertEqual(
            str(context.exception),
            "salary must be a number"
        )

    def test_negative_salary(self):
        with self.assertRaises(ValueError) as context:
            TeamLead("John", -100, "IT", "Python", 10)

        self.assertEqual(
            str(context.exception),
            "salary cannot be negative"
        )

    def test_invalid_department(self):
        with self.assertRaises(ValueError) as context:
            TeamLead("John",5000,"","Python",10)

        self.assertEqual(
            str(context.exception),
            "department must be a non-empty string"
        )

    def test_invalid_programming_language(self):
        with self.assertRaises(ValueError) as context:
            TeamLead("John",5000,"IT","",10)

        self.assertEqual(
            str(context.exception),
            "programming_language must be a non-empty string"
        )

    def test_invalid_team_size_type(self):
        with self.assertRaises(TypeError) as context:
            TeamLead("John",5000,"IT","Python","10")

        self.assertEqual(
            str(context.exception),
            "team_size must be an integer"
        )

    def test_negative_team_size(self):
        with self.assertRaises(ValueError) as context:
            TeamLead("John",5000,"IT","Python",-1)

        self.assertEqual(
            str(context.exception),
            "team_size cannot be negative"
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
