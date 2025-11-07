import connexion
from typing import Dict
from typing import Tuple
from typing import Union

from my_flask_api.models.answer import Answer  # noqa: E501
from my_flask_api.models.error import Error  # noqa: E501
from my_flask_api.models.question import Question  # noqa: E501
from my_flask_api.models.test_result import TestResult  # noqa: E501
from my_flask_api import util


def get_answers_by_question_id(question_id):  # noqa: E501
    """Ответы на вопрос

    Возвращает ответы по ID вопроса # noqa: E501

    :param question_id: Идентификатор вопроса
    :type question_id: int

    :rtype: Union[List[Answer], Tuple[List[Answer], int], Tuple[List[Answer], int, Dict[str, str]]
    """
    return 'do some magic!'


def get_questions_by_test_id(test_id):  # noqa: E501
    """Вопросы теста

    Возвращает вопросы для теста по ID теста # noqa: E501

    :param test_id: Идентификатор теста
    :type test_id: int

    :rtype: Union[List[Question], Tuple[List[Question], int], Tuple[List[Question], int, Dict[str, str]]
    """
    return 'do some magic!'


def post_test_result(body):  # noqa: E501
    """Обработка результатов теста

    Создает в БД запись о результатах прохождения теста, возвращает результат и обновляет счетчик скрепок пользователя # noqa: E501

    :param answer: 
    :type answer: list | bytes

    :rtype: Union[TestResult, Tuple[TestResult, int], Tuple[TestResult, int, Dict[str, str]]
    """
    answer = body
    if connexion.request.is_json:
        answer = [Answer.from_dict(d) for d in connexion.request.get_json()]  # noqa: E501
    return 'do some magic!'
