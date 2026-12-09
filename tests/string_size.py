from commons.formatting_utils import print_byte

text = "bonjouré!"

for byte in text.encode(encoding="latin9"):
    print_byte(byte)
