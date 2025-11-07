import unittest

from flask import json

from my_flask_api.models.answer import Answer  # noqa: E501
from my_flask_api.models.error import Error  # noqa: E501
from my_flask_api.models.question import Question  # noqa: E501
from my_flask_api.models.test_result import TestResult  # noqa: E501
from my_flask_api.test import BaseTestCase


class TestTestController(BaseTestCase):
    """TestController integration test stubs"""

    def test_get_answers_by_question_id(self):
        """Test case for get_answers_by_question_id

        Ответы на вопрос
        """
        query_string = [('question_id', my_flask_api.Id())]
        headers = { 
            'Accept': 'application/json;charset=UTF-8',
            'api_key': 'special-key',
        }
        response = self.client.open(
            '/v1/question/answers',
            method='GET',
            headers=headers,
            query_string=query_string)
        self.assert200(response,
                       'Response body is : ' + response.data.decode('utf-8'))

    def test_get_questions_by_test_id(self):
        """Test case for get_questions_by_test_id

        Вопросы теста
        """
        query_string = [('test_id', my_flask_api.Id())]
        headers = { 
            'Accept': 'application/json;charset=UTF-8',
            'api_key': 'special-key',
        }
        response = self.client.open(
            '/v1/test/questions',
            method='GET',
            headers=headers,
            query_string=query_string)
        self.assert200(response,
                       'Response body is : ' + response.data.decode('utf-8'))

    @unittest.skip("application/json;charset&#x3D;UTF-8 not supported by Connexion")
    def test_post_test_result(self):
        """Test case for post_test_result

        Обработка результатов теста
        """
        answer = [my_flask_api.Answer()]
        headers = { 
            'Accept': 'application/json;charset=UTF-8',
            'Content-Type': 'application/json;charset=UTF-8',
            'api_key': 'special-key',
        }
        response = self.client.open(
            '/v1/test/result',
            method='POST',
            headers=headers,
            data=json.dumps(answer),
            content_type='application/json;charset=UTF-8')
        self.assert200(response,
                       'Response body is : ' + response.data.decode('utf-8'))


if __name__ == '__main__':
    unittest.main()
