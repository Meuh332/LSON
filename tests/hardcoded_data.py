from MLSON.serializer import serialyzer
from commons.formatting_utils import print_byte

# data = 9_996_289_862_345_653_673
data = [1354, -34652, 234]
# data = [True, True, False, False, False, True, False]

serializedData, size = serialyzer.serialize(data)

for byte in serializedData:
    print_byte(byte)
