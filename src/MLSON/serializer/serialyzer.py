from .NoneType import get as getNone
from .numberType import get as getnumber
from .listHandler import get as getlist
from .boolType import get as getBool
from .floatsType import get as getFloat
from .stringType import get as getString
from .dictType import get as getDict

from typing import Literal

_dictType: Literal["KVL", "PAIR", "auto"] = "auto"

def serialize(data: None | list | bool | int | float | str | dict, dictType: Literal["KVL", "PAIR"] = "auto") -> tuple[bytes, int]:
    global _dictType
    """
    Sérializer LSON, sérialise une donnée python de format JSON en LSON.
    :param data: La donnée à sérialiser
    :param dictType: Spécification d'un type de dictionnaire précis
    :return: La donnée sérialisée sous forme de bytes
    """

    _dictType = dictType

    return _serialize(data)

def _serialize(data: None | list | bool | int | float | str | dict) -> tuple[bytes, int]:
    """
    Sérializer LSON, sérialise une donnée python de format JSON en LSON.
    :param data: La donnée à sérialiser
    :return: La donnée sérialisée sous forme de bytes
    """

    if isinstance(data, bool):
        return getBool(data)[0].to_bytes(1, "big"), 1
    elif data is None:
        return getNone()[0].to_bytes(1, "big"), 1
    elif isinstance(data, int):
        value, size = getnumber(data)
        return value.to_bytes(size, "big"), size
    elif isinstance(data, list):
        return getlist(data, _serialize)
    elif isinstance(data, float):
        value, size = getFloat(data)
        return value.to_bytes(size, "big"), size
    elif isinstance(data, str):
        return getString(data)
    elif isinstance(data, dict):
        return getDict(data, _serialize, _dictType)
    else:
        raise TypeError(f"Type {type(data)} not supported for serialization")
