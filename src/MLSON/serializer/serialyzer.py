"""
Sérialiseur LSON, permettant de sérialiser les données de manière très compactes sans compression.
"""

from .NoneType import get as getNone
from .numberType import get as getnumber
from .listHandler import get as getlist
from .boolType import get as getBool
from .floatsType import get as getFloat
from .stringType import get as getString
from .dictType import get as getDict

from typing import Literal
from io import BufferedWriter
from os import PathLike


_dictType: Literal["KVL", "PAIR", "auto"] = "auto"

def dump(data: None | list | bool | int | float | str | dict, file: BufferedWriter | int | str | bytes | PathLike[str] | PathLike[bytes], dictType: Literal["KVL", "PAIR"] = "auto") -> None:
    """
    Sérializer LSON, sérialise une donnée python de format JSON en LSON et l'écrit dans un fichier.
    :param data: La donnée à sérialiser
    :param file: Fichier ou path du fichier dans lequel écrire
    :param dictType: Spécification d'un type de dictionnaire précis
    :return: La donnée sérialisée sous forme de bytes
    """

    if not isinstance(file, BufferedWriter):
        with open(file, "wb") as file:
            file.write(dumpb(data, dictType))
    else:
        file.write(dumpb(data, dictType))

def dumpb(data: None | list | bool | int | float | str | dict, dictType: Literal["KVL", "PAIR"] = "auto") -> bytes:
    """
    Sérializer LSON, sérialise une donnée python de format JSON en LSON.
    :param data: La donnée à sérialiser
    :param dictType: Spécification d'un type de dictionnaire précis
    :return: La donnée sérialisée sous forme de bytes
    """
    return serialize(data, dictType)[0]

def serialize(data: None | list | bool | int | float | str | dict, dictType: Literal["KVL", "PAIR"] = "auto") -> tuple[bytes, int]:
    """
    Sérializer LSON, sérialise une donnée python de format JSON en LSON.
    :param data: La donnée à sérialiser
    :param dictType: Spécification d'un type de dictionnaire précis
    :return: La donnée sérialisée sous forme de bytes et sa taille
    """
    global _dictType

    _dictType = dictType

    return _serialize(data)

def _serialize(data: None | list | bool | int | float | str | dict) -> tuple[bytes, int]:
    """
    Sérializer LSON, sérialise une donnée python de format JSON en LSON.
    :param data: La donnée à sérialiser
    :return: La donnée sérialisée sous forme de bytes et sa taille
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
