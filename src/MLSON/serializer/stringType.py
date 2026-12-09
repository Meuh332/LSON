"""
Serializer pour les valeur textuelles
"""
from decimal import Decimal
from .numberType import get as getNumber

lat9_type_indicator = b"t"
utf8_type_indicator = b"T"

end_indicator = b"f"

int_lat9_type_indicator = int.from_bytes(lat9_type_indicator, "big")
int_utf_type_indicator = int.from_bytes(utf8_type_indicator, "big")

int_end_indicator = int.from_bytes(end_indicator, "big")

def get(data: str, encoding: str | None = None) -> tuple[bytes, int]:
    """
    Retourne la représentation d'une valeur textuelle
    :param data: Le texte à sérialiser
    :param encoding: Forcer un encodage, erreur en cas de non-compatibilité avec la donnée.
    :return: La donnée et le nombre d'octets qu'elle prend.
    """

    if encoding is None:
        try:
            encoded_data = data.encode(encoding="latin9")
            type_indicator = lat9_type_indicator
        except UnicodeEncodeError:
            encoded_data = data.encode()
            type_indicator = utf8_type_indicator

        return type_indicator + encoded_data + end_indicator, len(encoded_data) + 2

    else:
        encoded_data = data.encode(encoding=encoding)

        return utf8_type_indicator + encoded_data + end_indicator, len(encoded_data) + 2
