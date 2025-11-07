import connexion
from typing import Dict
from typing import Tuple
from typing import Union

from my_flask_api.models.error import Error  # noqa: E501
from my_flask_api.models.theory import Theory  # noqa: E501
from my_flask_api import util


def get_theory_by_id(theory_id):  # noqa: E501
    """Теория по теме

    Возвращает теоретический материал по ID теории # noqa: E501

    :param theory_id: Идентификатор теории
    :type theory_id: int

    :rtype: Union[Theory, Tuple[Theory, int], Tuple[Theory, int, Dict[str, str]]
    """
    return 'do some magic!'
