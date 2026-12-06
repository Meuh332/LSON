"""
Serializer pour les valeurs numériques byte et ubyte
"""

positive_byte_type_indicator = b"p"
negative_byte_type_indicator = b"P"

positive_int_type_indicator = b"i"
negative_int_type_indicator = b"I"

positive_long_type_indicator = b"l"
negative_long_type_indicator = b"L"

positive_extended_type_indicator = b"e"
negative_extended_type_indicator = b"E"

int_positive_byte_type_indicator = int.from_bytes(positive_byte_type_indicator, "big")
int_negative_byte_type_indicator = int.from_bytes(negative_byte_type_indicator, "big")

int_positive_int_type_indicator = int.from_bytes(positive_int_type_indicator, "big")
int_negative_int_type_indicator = int.from_bytes(negative_int_type_indicator, "big")

int_positive_long_type_indicator = int.from_bytes(positive_long_type_indicator, "big")
int_negative_long_type_indicator = int.from_bytes(negative_long_type_indicator, "big")

int_positive_extended_type_indicator = int.from_bytes(positive_extended_type_indicator, "big")
int_negative_extended_type_indicator = int.from_bytes(negative_extended_type_indicator, "big")

byteLimit = 256
intLimit = 2**16
longLimit = 2**32
extendedLimit = 2**64

def get(value: int) -> tuple[int, int]:
    """
    Retourne la représentation d'une valeur numérique
    :param value: La valeur
    :return: la donnée et le nombre d'octets qu'elle prend
    """
    positive = value >= 0

    value = abs(value)

    if value < 256:
        if positive:
            return int_positive_byte_type_indicator << 8 | value, 2
        else:
            return int_negative_byte_type_indicator << 8 | value, 2
    elif value < intLimit:
        if positive:
            return int_positive_int_type_indicator << 16 | value, 3
        else:
            return int_negative_int_type_indicator << 16 | value, 3
    elif value < longLimit:
        if positive:
            return int_positive_long_type_indicator << 32 | value, 5
        else:
            return int_negative_long_type_indicator << 32 | value, 5
    elif value < extendedLimit:
        if positive:
            return int_positive_extended_type_indicator << 64 | value, 9
        else:
            return int_negative_extended_type_indicator << 64 | value, 9
    else:
        print(value)
        raise ValueError("Value is too large to be serialized")
