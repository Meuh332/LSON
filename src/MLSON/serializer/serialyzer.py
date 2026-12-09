from .NoneType import get as getNone
from .numberType import get as getnumber
from .listHandler import get as getlist
from .boolType import get as getBool
from .floatsType import get as getFloat
from .stringType import get as getString

def serialize(data: None | list | bool | int | float | str) -> tuple[bytes, int]:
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
        return getlist(data, serialize)
    elif isinstance(data, float):
        value, size = getFloat(data)
        return value.to_bytes(size, "big"), size
    elif isinstance(data, str):
        return getString(data)
    else:
        raise TypeError(f"Type {type(data)} not supported for serialization")
