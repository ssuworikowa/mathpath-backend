import unittest

from flask import json

from my_flask_api.models.error import Error  # noqa: E501
from my_flask_api.models.inventory_inner import InventoryInner  # noqa: E501
from my_flask_api.models.prize import Prize  # noqa: E501
from my_flask_api.test import BaseTestCase


class TestFortuneWheelController(BaseTestCase):
    """FortuneWheelController integration test stubs"""

    def test_delete_prize_inventary(self):
        """Test case for delete_prize_inventary

        Использовать приз
        """
        query_string = [('prize_id', my_flask_api.Id())]
        headers = { 
            'Accept': 'application/json;charset=UTF-8',
            'api_key': 'special-key',
        }
        response = self.client.open(
            '/v1/fortuneWheel/{student_id}'.format(student_id=my_flask_api.Id()),
            method='DELETE',
            headers=headers,
            query_string=query_string)
        self.assert200(response,
                       'Response body is : ' + response.data.decode('utf-8'))

    def test_get_fortune_wheel_prizes(self):
        """Test case for get_fortune_wheel_prizes

        Список призов
        """
        headers = { 
            'Accept': 'application/json;charset=UTF-8',
            'api_key': 'special-key',
        }
        response = self.client.open(
            '/v1/fortuneWheel',
            method='GET',
            headers=headers)
        self.assert200(response,
                       'Response body is : ' + response.data.decode('utf-8'))

    def test_get_inventory_by_student_id(self):
        """Test case for get_inventory_by_student_id

        Получаем инвентарь студента
        """
        headers = { 
            'Accept': 'application/json;charset=UTF-8',
            'api_key': 'special-key',
        }
        response = self.client.open(
            '/v1/fortuneWheel/{student_id}'.format(student_id=my_flask_api.Id()),
            method='GET',
            headers=headers)
        self.assert200(response,
                       'Response body is : ' + response.data.decode('utf-8'))

    @unittest.skip("application/json;charset&#x3D;UTF-8 not supported by Connexion")
    def test_post_prize_in_inventory(self):
        """Test case for post_prize_in_inventory

        Результат прокрутки колеса Фортуны
        """
        request_body = [56]
        query_string = [('prize_id', my_flask_api.Id())]
        headers = { 
            'Accept': 'application/json;charset=UTF-8',
            'Content-Type': 'application/json;charset=UTF-8',
            'api_key': 'special-key',
        }
        response = self.client.open(
            '/v1/fortuneWheel/{student_id}'.format(student_id=my_flask_api.Id()),
            method='POST',
            headers=headers,
            data=json.dumps(request_body),
            content_type='application/json;charset=UTF-8',
            query_string=query_string)
        self.assert200(response,
                       'Response body is : ' + response.data.decode('utf-8'))

    @unittest.skip("application/json;charset&#x3D;UTF-8 not supported by Connexion")
    def test_put_count_clips_from_fortune_wheel(self):
        """Test case for put_count_clips_from_fortune_wheel

        Результат прокрутки колеса Фортуны
        """
        body = 56
        headers = { 
            'Accept': 'application/json;charset=UTF-8',
            'Content-Type': 'application/json;charset=UTF-8',
            'api_key': 'special-key',
        }
        response = self.client.open(
            '/v1/fortuneWheel/{student_id}'.format(student_id=my_flask_api.Id()),
            method='PUT',
            headers=headers,
            data=json.dumps(body),
            content_type='application/json;charset=UTF-8')
        self.assert200(response,
                       'Response body is : ' + response.data.decode('utf-8'))


if __name__ == '__main__':
    unittest.main()
