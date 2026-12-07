"""
Serializer pour les listes
"""
from .boolType import get_bulk as boolBulk
from .NoneType import get_bulk as noneBulk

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

    todo_serializing = []

    last_type = None

    for e in data:
        t = type(e)
        new = True
        if t == last_type:
            if t == bool:
                todo_serializing[-1][1].append(e)
                new = False
            elif e is None:
                todo_serializing[-1][1] += 1
                new = False

        if new:
            if e is not None:
                todo_serializing.append([
                    t,
                    [e]
                ])
            else:
                todo_serializing.append([
                    None,
                    1
                ])

        last_type = t

    for i, e in enumerate(todo_serializing):
        e_type, e_content = e
        if e_type is None:
            if e_content == 1:
                e_content = [None]
            else:
                serialized_element, size = noneBulk(e_content)

                serializedData += serialized_element.to_bytes(size, "big")
                totalLength += size

                continue
        elif e_type == bool:
            if len(e_content) == 1:
                e_content = [e_content[0]]
            else:
                serialized_element, size = boolBulk(e_content)

                serializedData += serialized_element.to_bytes(size, "big")
                totalLength += size

                continue

        serialized_element, size = serializer(e_content[0])
        serializedData += serialized_element
        totalLength += size

    serializedData += end_indicator

    return serializedData, totalLength
