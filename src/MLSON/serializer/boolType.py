"""
Serializer pour les valeur booléenne
"""
import random

type_indicator = b"b"       # est utilisé pour définir False
large_type_indicator = b"B" # est utilisé pour définir True

bulk_type_indicator = b"s"
large_bulk_type_indicator = b"S"

int_type_indicator = int.from_bytes(type_indicator, "big")
int_large_type_indicator = int.from_bytes(large_type_indicator, "big")

int_bulk_type_indicator = int.from_bytes(bulk_type_indicator, "big")
int_large_bulk_type_indicator = int.from_bytes(large_bulk_type_indicator, "big")

def get(value: bool) -> tuple[int, int]:
    """
    Retourne la représentation d'une valeur booléenne
    :param value: La donnée.
    :return: La donnée et le nombre d'octets qu'elle prend.
    """

    if value:
        return int_type_indicator, 1

    else:
        return int_large_type_indicator, 1


def get_bulk(values: tuple[bool] | list[bool]) -> tuple[int, int]:
    """
    Retourne la représentation d'une suite de valeurs booléennes de grande taille
    :param values: Les données
    :return: la donnée et le nombre d'octets qu'elle prend
    """

    amount = len(values)
    assert amount > 0
    assert amount <= 65_536

    byte_amount = amount // 8

    if amount & 7:
        byte_amount += 1

    byte_shift = byte_amount * 8

    data = 0
    for i, value in enumerate(values):
        data |= value << i

    if amount <= 256:
        return (int_bulk_type_indicator << (byte_shift + 8)) | (amount - 1) << byte_shift | data << (8 - amount & 7), byte_amount + 2

    else:
        return (int_large_bulk_type_indicator << (byte_shift + 16)) | (amount - 1) << byte_shift | data << (8 - amount & 7), byte_amount + 3

# n, a = get_bulk([random.random() > .5 for x in range(34255)])
# print(a)
# print(print("\n".join(f"{b:08b}" for b in n.to_bytes(max(1, (n.bit_length() + 7) // 8), "big"))))
