import connexion
from typing import Dict
from typing import Tuple
from typing import Union

from my_flask_api.models.card import Card  # noqa: E501
from my_flask_api.models.error import Error  # noqa: E501
from my_flask_api import util


def get_cards_by_topic_id(topic_id):  # noqa: E501
    """Карточки по теме

    Возвращает массив карточек по ID темы # noqa: E501

    :param topic_id: Идентификатор темы
    :type topic_id: int

    :rtype: Union[List[Card], Tuple[List[Card], int], Tuple[List[Card], int, Dict[str, str]]
    """
    return 'do some magic!'
