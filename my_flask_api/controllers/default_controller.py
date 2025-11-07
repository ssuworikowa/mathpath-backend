import connexion
from typing import Dict
from typing import Tuple
from typing import Union

from my_flask_api.models.error import Error  # noqa: E501
from my_flask_api.models.log_in import LogIn  # noqa: E501
from my_flask_api import util


def login_student(body):  # noqa: E501
    """Авторизация пользователя

     # noqa: E501

    :param log_in: 
    :type log_in: dict | bytes

    :rtype: Union[str, Tuple[str, int], Tuple[str, int, Dict[str, str]]
    """
    log_in = body
    if connexion.request.is_json:
        log_in = LogIn.from_dict(connexion.request.get_json())  # noqa: E501
    return 'do some magic!'
