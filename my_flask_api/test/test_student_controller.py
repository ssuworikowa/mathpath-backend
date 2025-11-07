import unittest

from flask import json

from my_flask_api.models.error import Error  # noqa: E501
from my_flask_api.models.student import Student  # noqa: E501
from my_flask_api.test import BaseTestCase


class TestStudentController(BaseTestCase):
    """StudentController integration test stubs"""

    def test_get_student_by_id(self):
        """Test case for get_student_by_id

        Аккаунт студента
        """
        headers = { 
            'Accept': 'application/json;charset=UTF-8',
            'api_key': 'special-key',
        }
        response = self.client.open(
            '/v1/student/{student_id}'.format(student_id=my_flask_api.Id()),
            method='GET',
            headers=headers)
        self.assert200(response,
                       'Response body is : ' + response.data.decode('utf-8'))

    def test_logout_student(self):
        """Test case for logout_student

        Выйти из системы.
        """
        headers = { 
            'Accept': 'application/json;charset=UTF-8',
            'api_key': 'special-key',
        }
        response = self.client.open(
            '/v1/user/logout',
            method='GET',
            headers=headers)
        self.assert200(response,
                       'Response body is : ' + response.data.decode('utf-8'))


if __name__ == '__main__':
    unittest.main()
