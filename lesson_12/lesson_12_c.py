import unittest
from assertpy import assert_that, soft_assertions

def soft_assert(actual_result, expected_result):
    list_of_assert = []
    for index, value in enumerate(actual_result):
        try:
            assert value == expected_result[index], f'Actual {value} result is not equal to expected result {expected_result[index]}'
        except AssertionError as error:
            list_of_assert.append(str(error))
    assert len(list_of_assert) == 0, '\n'.join(list_of_assert)

class UnitTest(unittest.TestCase):
    def test_assert(self):
        self.assertEqual(200, 200)
        assert 200 == 200
        assert_that(200).is_equal_to(200)

        self.assertIn(200, [1, 2, 200])
        soft_assert([200, 2, 'a'], [200, 2, 'a'])

        with soft_assertions():
            assert_that(200).is_equal_to(200)
            assert_that(1, 'some comment 1').is_true()
            assert_that(0, 'some comment 2').is_not_none()

        # assert 200 == 200
        # assert 2 != 2
        # assert 'a' == 'a'

if __name__ == '__main__':
    un_test = unittest.main(verbosity=2)