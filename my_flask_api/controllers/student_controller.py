import connexion
from typing import Dict
from typing import Tuple
from typing import Union

from my_flask_api.models.error import Error  # noqa: E501
from my_flask_api.models.student import Student  # noqa: E501
from my_flask_api import util


def get_student_by_id(student_id):  # noqa: E501
    """Аккаунт студента

    Запрашиваются данные студента по его ID # noqa: E501

    :param student_id: 
    :type student_id: int

    :rtype: Union[Student, Tuple[Student, int], Tuple[Student, int, Dict[str, str]]
    """
    return 'do some magic!'


def logout_student():  # noqa: E501
    """Выйти из системы.

    Завершает текущий сеанс вошедшего в систему пользователя. # noqa: E501


    :rtype: Union[None, Tuple[None, int], Tuple[None, int, Dict[str, str]]
    """
    return 'do some magic!'
