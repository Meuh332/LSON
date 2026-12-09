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

    data = str(data)

    if "e" in data:
        raise ValueError("Scientific notation is not supported yet")
    integer_part, decimal_part = data.split(".")

    number = int(integer_part + decimal_part)

    final_result = (int_type_indicator << 8) | len(decimal_part)

    result, size = getNumber(number)

    final_result <<= 8 * size
    final_result |= result

    return final_result, 2 + size

# TODO: optimize the hell out of this (and implement doubles for precision)