import connexion
from typing import Dict
from typing import Tuple
from typing import Union

from my_flask_api.models.error import Error  # noqa: E501
from my_flask_api.models.test_info import TestInfo  # noqa: E501
from my_flask_api import util


def get_test_info_by_id(test_id):  # noqa: E501
    """Информация о тесте для пользователя

    Возвращает информацию о тесте по ID теста # noqa: E501

    :param test_id: Идентификатор теста
    :type test_id: int

    :rtype: Union[TestInfo, Tuple[TestInfo, int], Tuple[TestInfo, int, Dict[str, str]]
    """
    return 'do some magic!'
