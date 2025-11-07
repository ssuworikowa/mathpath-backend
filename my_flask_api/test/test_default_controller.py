import unittest

from flask import json

from my_flask_api.models.error import Error  # noqa: E501
from my_flask_api.models.log_in import LogIn  # noqa: E501
from my_flask_api.test import BaseTestCase


class TestDefaultController(BaseTestCase):
    """DefaultController integration test stubs"""

    def test_login_student(self):
        """Test case for login_student

        Авторизация пользователя
        """
        log_in = {"password":"C67sl9pol","username":"konstantin.konstantinopolsky"}
        headers = { 
            'Accept': 'application/json',
            'Content-Type': 'application/json',
        }
        response = self.client.open(
            '/v1/auth/login',
            method='POST',
            headers=headers,
            data=json.dumps(log_in),
            content_type='application/json')
        self.assert200(response,
                       'Response body is : ' + response.data.decode('utf-8'))


if __name__ == '__main__':
    unittest.main()
