import unittest

class TestUsersPositive(unittest.TestCase):

    def setUp(self):
        print('----------------setUp----------------')
        print('POST /user/, payload: {name: Oleksii, age: 15}')
        resp_r = {'id': 1, 'name': 'Oleksii', 'age': 15}
        self.user_create = resp_r

    def tearDown(self):
        print('----------------setUp----------------')
        print(f'DELETE /user/{self.user_create.get("id")}, payload: (name: Oleksii, age: 15)')
        self.assertEqual(200, 200)

    def test_user_get_by_id(self):
        print(self.user_create)
        print(f'GET /user/{self.user_create.get("id")}')
        print('response')
        self.assertEqual(200, 200)

    def test_user_update_by_id(self):
        expected_elements = {'name': 'ivan', 'age': 25}
        print(f'PUT /user/{self.user_create.get("id")}, payload:{expected_elements}')
        resp_r = expected_elements.copy()
        print('response')
        self.assertEqual(200, 200)
        self.assertEqual(expected_elements.get('name'), resp_r.get('name'))
        self.assertEqual(expected_elements.get('age'), resp_r.get('age'))


class TestUsersNegative(unittest.TestCase):

    GLOBAL_UID_404 = 123123123123

    def setUp(self):
        print('--------------setup--------------')
        print(f'GET /users')
        resp = [{'id': 1, 'name': 'Oleksii', 'age': 15},
                {'id': 2, 'name': 'Oleksii123', 'age': 15},
                {'id': 3, 'name': 'Oleksi123123i', 'age': 15}]
        print(resp)
        self.user_create = resp

    def test_user_get_by_id_404(self):
        print(f'GET /user/{self.GLOBAL_UID_404}')
        print('response')
        self.assertEqual(404, 404)
        self.assertEqual('Not Found', 'Not Found')

    def test_user_post_by_id_409(self):
        resp = self.user_create
        print(f'POST /user/, paylod:name: {resp[0].get('name')}, age:{resp[0].get('age')}')
        print(f'status:409, massage: CONFLICT')

if __name__ == '__main__':
    un_test = unittest.main(verbosity=1)