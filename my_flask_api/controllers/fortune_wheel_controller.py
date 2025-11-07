import connexion
from typing import Dict
from typing import Tuple
from typing import Union

from my_flask_api.models.error import Error  # noqa: E501
from my_flask_api.models.inventory_inner import InventoryInner  # noqa: E501
from my_flask_api.models.prize import Prize  # noqa: E501
from my_flask_api import util


def delete_prize_inventary(student_id, prize_id):  # noqa: E501
    """Использовать приз

    Удаляет использованный приз из инвентаря, используя ID студента и приза # noqa: E501

    :param student_id: 
    :type student_id: int
    :param prize_id: 
    :type prize_id: int

    :rtype: Union[List[InventoryInner], Tuple[List[InventoryInner], int], Tuple[List[InventoryInner], int, Dict[str, str]]
    """
    return 'do some magic!'


def get_fortune_wheel_prizes():  # noqa: E501
    """Список призов

    Получить список призов для колеса фортуны # noqa: E501


    :rtype: Union[List[Prize], Tuple[List[Prize], int], Tuple[List[Prize], int, Dict[str, str]]
    """
    return 'do some magic!'


def get_inventory_by_student_id(student_id):  # noqa: E501
    """Получаем инвентарь студента

    Получаем массив призов, которые выигрывал пользователь # noqa: E501

    :param student_id: 
    :type student_id: int

    :rtype: Union[List[InventoryInner], Tuple[List[InventoryInner], int], Tuple[List[InventoryInner], int, Dict[str, str]]
    """
    return 'do some magic!'


def post_prize_in_inventory(student_id, prize_id, body):  # noqa: E501
    """Результат прокрутки колеса Фортуны

    Помещает полученный приз в инвентарь пользователя # noqa: E501

    :param student_id: 
    :type student_id: int
    :param prize_id: 
    :type prize_id: int
    :param request_body: 
    :type request_body: List[int]

    :rtype: Union[List[InventoryInner], Tuple[List[InventoryInner], int], Tuple[List[InventoryInner], int, Dict[str, str]]
    """
    request_body = body
    return 'do some magic!'


def put_count_clips_from_fortune_wheel(student_id, body):  # noqa: E501
    """Результат прокрутки колеса Фортуны

    Снимает скрепки за прокрутку со счета студента # noqa: E501

    :param student_id: 
    :type student_id: int
    :param body: 
    :type body: int

    :rtype: Union[int, Tuple[int, int], Tuple[int, int, Dict[str, str]]
    """
    body = body
    return 'do some magic!'
