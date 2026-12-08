"""
Serializer pour les valeur flottante
"""
from decimal import Decimal
from .numberType import get as getNumber

type_indicator = b"d"

int_type_indicator = int.from_bytes(type_indicator, "big")

def get(data: float) -> tuple[int, int]:
    """
    Retourne la représentation d'une valeur flottante
    :return: La donnée et le nombre d'octets qu'elle prend.
    """

    num = Decimal(str(data))
    integer_part = int(num)
    decimal_part = abs(num - integer_part)

    decimal_part = int(decimal_part * (10 ** (len(str(decimal_part)) - 2)))

    final_result = int_type_indicator

    result, size1 = getNumber(integer_part)

    final_result <<= 8 * size1
    final_result |= result

    decimal_part, size2 = getNumber(decimal_part)

    final_result <<= 8 * size2
    final_result |= decimal_part

    return final_result, 1 + size1 + size2

# TODO: optimize the hell out of this