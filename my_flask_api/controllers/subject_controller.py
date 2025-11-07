import connexion
from typing import Dict
from typing import Tuple
from typing import Union

from my_flask_api.models.error import Error  # noqa: E501
from my_flask_api.models.subject import Subject  # noqa: E501
from my_flask_api.models.topic import Topic  # noqa: E501
from my_flask_api import util


def get_subjects():  # noqa: E501
    """Список предметов

    Возвращает все предметы # noqa: E501


    :rtype: Union[List[Subject], Tuple[List[Subject], int], Tuple[List[Subject], int, Dict[str, str]]
    """
    return 'do some magic!'


def get_topics_by_subject_id(subject_id):  # noqa: E501
    """Темы предмета

    По ID предмета получаем список всех тем (этого предмета) # noqa: E501

    :param subject_id: Идентификатор предмета
    :type subject_id: int

    :rtype: Union[List[Topic], Tuple[List[Topic], int], Tuple[List[Topic], int, Dict[str, str]]
    """
    return 'do some magic!'
