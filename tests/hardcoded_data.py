from MLSON.serializer import serialyzer
from commons.formatting_utils import print_byte

# data = 9_996_289_862_345_653_673
# data = [1354, -34652, 234]
# data = [True, True, False, False, False, True, False, 14, 15, None, None, None, 31452, True, True, False, [14], None, True]
# data = 14567.23745
data = {
    "a": 1,
    "b": 2,
    "c": 3
}

serializedData, size = serialyzer.serialize(data, dictType="PAIR")

for byte in serializedData:
    print_byte(byte)

print(f"size: {size}")
