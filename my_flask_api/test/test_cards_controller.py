import unittest

from flask import json

from my_flask_api.models.card import Card  # noqa: E501
from my_flask_api.models.error import Error  # noqa: E501
from my_flask_api.test import BaseTestCase


class TestCardsController(BaseTestCase):
    """CardsController integration test stubs"""

    def test_get_cards_by_topic_id(self):
        """Test case for get_cards_by_topic_id

        Карточки по теме
        """
        query_string = [('topic_id', my_flask_api.Id())]
        headers = { 
            'Accept': 'application/json;charset=UTF-8',
            'api_key': 'special-key',
        }
        response = self.client.open(
            '/v1/topic/cards',
            method='GET',
            headers=headers,
            query_string=query_string)
        self.assert200(response,
                       'Response body is : ' + response.data.decode('utf-8'))


if __name__ == '__main__':
    unittest.main()
