from .NoneType import get as getNone
from .NoneType import get_bulk as getBulkNone
from .numberType import get as getnumber
from .listHandler import get as getlist
from .boolType import get as getBool
from .boolType import get_bulk as getBulkBool


def serialize(data: list | None | bool | int) -> tuple[bytes, int]:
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
        return value.to_bytes(size, "big"), value
    elif isinstance(data, list):
        value, size = getlist(data, serialize)
        return value, size
    else:
        raise TypeError(f"Type {type(data)} not supported for serialization")
