def print_byte(byte: int) -> None:
    """
    Affiche un octet sous forme binaire, décimale, hexadécimale et ASCII si c'est une lettre.
    :param byte: L'octet à afficher
    :return: None
    """

    binary = f"{byte:08b}"
    decimal = f"{byte}"
    hexadecimal = f"{byte:02x}"
    ascii_char = chr(byte) if 65 <= byte <= 90 or 97 <= byte <= 122 else "."

    print(f"|{binary}| ({decimal}) ({hexadecimal}) ({ascii_char})")
