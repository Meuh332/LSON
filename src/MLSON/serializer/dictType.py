"""
Serializer pour les dictionnaires
"""
from typing import Any, Literal
from .stringType import get as getString

pair_type_indicator = b"o"
kvl_type_indicator = b"O"

end_indicator = b"f"

int_pair_type_indicator = int.from_bytes(pair_type_indicator, "big")
int_kvl_type_indicator = int.from_bytes(kvl_type_indicator, "big")

int_end_indicator = int.from_bytes(end_indicator, "big")

def get(data: dict[str, Any], serializer, dictType: Literal["KVL", "PAIR", "auto"] = "auto") -> tuple[bytes, int]:
    """
    Retourne la représentation d'un dictionnaire en KVL ou PAIR
    :param dictType: Spécification d'un type de dictionnaire précis
    :param serializer: La méthode de sérialisation de x: Any
    :param data: La donnée.
    :return: La donnée et le nombre d'octets qu'elle prend.
    """
    if dictType == "auto":
        if len(data) < 256:
            return get_kvl(data, serializer)
        else:
            return get_pair(data, serializer)
    elif dictType == "PAIR":
        return get_pair(data, serializer)
    elif dictType == "KVL":
        return get_kvl(data, serializer)
    else:
        raise ValueError("Incorrect dictType !")


def get_kvl(data: dict[str, Any], serializer) -> tuple[bytes, int]:
    """
    Retourne la représentation d'un dictionnaire en kvl
    :param serializer: La méthode de sérialisation de x: Any
    :param data: La donnée.
    :return: La donnée et le nombre d'octets qu'elle prend.
    """

    if len(data) > 255:
        raise ValueError("Kvl dicts can't exceed 255 elements")

    result = kvl_type_indicator + len(data).to_bytes()
    size = 2

    for k in data.keys():
        key, keySize = getString(k)

        result += key
        size += keySize

    for v in data.values():
        value, valueSize = serializer(v)

        result += value
        size += valueSize

    return result, size


def get_pair(data: dict[str, Any], serializer) -> tuple[bytes, int]:
    """
    Retourne la représentation d'un dictionnaire en pair
    :param serializer: La méthode de sérialisation de x: Any
    :param data: La donnée.
    :return: La donnée et le nombre d'octets qu'elle prend.
    """

    result = pair_type_indicator
    size = 1

    for k, v in data.items():
        key, keySize = getString(k)
        result += key
        size += keySize

        value, valueSize = serializer(v)
        result += value
        size += valueSize

    return result + end_indicator, size + 1

# n, a = get_bulk([random.random() > .5 for x in range(34255)])
# print(a)
# print(print("\n".join(f"{b:08b}" for b in n.to_bytes(max(1, (n.bit_length() + 7) // 8), "big"))))
