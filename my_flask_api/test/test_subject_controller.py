import unittest

from flask import json

from my_flask_api.models.error import Error  # noqa: E501
from my_flask_api.models.subject import Subject  # noqa: E501
from my_flask_api.models.topic import Topic  # noqa: E501
from my_flask_api.test import BaseTestCase


class TestSubjectController(BaseTestCase):
    """SubjectController integration test stubs"""

    def test_get_subjects(self):
        """Test case for get_subjects

        Список предметов
        """
        headers = { 
            'Accept': 'application/json;charset=UTF-8',
            'api_key': 'special-key',
        }
        response = self.client.open(
            '/v1/subjects',
            method='GET',
            headers=headers)
        self.assert200(response,
                       'Response body is : ' + response.data.decode('utf-8'))

    def test_get_topics_by_subject_id(self):
        """Test case for get_topics_by_subject_id

        Темы предмета
        """
        query_string = [('subject_id', my_flask_api.Id())]
        headers = { 
            'Accept': 'application/json;charset=UTF-8',
            'api_key': 'special-key',
        }
        response = self.client.open(
            '/v1/subject/topics',
            method='GET',
            headers=headers,
            query_string=query_string)
        self.assert200(response,
                       'Response body is : ' + response.data.decode('utf-8'))


if __name__ == '__main__':
    unittest.main()
