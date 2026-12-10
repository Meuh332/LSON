"""
Sérialiseur LSON, permettant de désérialiser les données sérialisées avec LSON.
"""

_special_format = "utf-8"

def deserialize(data: bytes, special_format: str = "utf-8") -> None | list | bool | int | float | str | dict:
    global _special_format

    _special_format = special_format

    return _deserialize(data)

def _deserialize(data: bytes) -> None | list | bool | int | float | str | dict:

