import unittest
from assertpy import assert_that

class MyTest(unittest.TestCase):
    def test_example(self):
        # Ваш код для перевірки правильності
        value_1 = True
        assert_that(value_1).is_true()
        assert value_1 == True
        assert 1 == 1

    def test_example_fail(self):
        value_1 = True
        self.assertTrue(value_1)
        # assert 1 == 2

SOME_VALUE = 5

def fn_1(v1, v2):
    return str(v1) + str(v2)

def fn_2(n1, n2):
    return int(n1) - int(n2)

