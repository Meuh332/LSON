"""
Serializer pour les listes
"""

type_indicator = b"a"
fixed_size_indicator = b"A"
end_indicator = b"f"

int_type_indicator = int.from_bytes(type_indicator, "big")
int_fixed_size_indicator = int.from_bytes(fixed_size_indicator, "big")
int_end_indicator = int.from_bytes(end_indicator, "big")

def get(data: list, serializer) -> tuple[bytes, int]:
    """
    Retourne la représentation d'une liste.
    :param data: La liste.
    :return: La donnée et le nombre d'octets qu'elle prend
    """

    totalLength = 2
    serializedData = type_indicator

    for i, e in enumerate(data):
        serialized_element, size = serializer(e)

        serializedData += serialized_element

        totalLength += size

    serializedData += end_indicator

    return serializedData, totalLength
