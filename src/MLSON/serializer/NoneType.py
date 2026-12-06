"""
Serializer pour les valeur None/null
"""

type_indicator = b"n"
large_type_indicator = b"N"

singular_type_indicator = b"V"

int_type_indicator = int.from_bytes(type_indicator, "big")
int_large_type_indicator = int.from_bytes(large_type_indicator, "big")

int_singular_type_indicator = int.from_bytes(singular_type_indicator, "big")

def get() -> tuple[int, int]:
    """
    Retourne la représentation d'une valeur None/null
    :return: La donnée et le nombre d'octets qu'elle prend.
    """

    return int_singular_type_indicator, 1

def get_bulk(amount: int) -> tuple[int, int]:
    """
    Retourne la représentation d'une suite de valeurs Nones/nulls
    :param amount: La quantité de Nones/nulls consécutifs
    :return: la donnée et le nombre d'octets qu'elle prend
    """
    assert amount > 0
    assert amount <= 65_536

    if amount <= 256:
        return (int_type_indicator << 8) | amount - 1, 2

    else:
        return (int_large_type_indicator << 16) | amount - 1, 3
