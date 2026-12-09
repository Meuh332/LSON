# LSON

JSON, mais la structure est organisée de manière plus optimale pour atteindre des tailles de fichiers plus petites.

### Ce que LSON ne fait pas ❌
Il ne compresse pas le fichier en lui-même et les données restent en clair,
Ce qui veut dire que le résultat peut toujours être rendu plus compacte avec de la compression.

### Ce qu'il fait réelement 👉
Il organise les données afin de rendre chaque bit (ou presque) utile,

Example:
[True, True, False, False, True] -> l|5|00011001 (les '|' indiquant les différents octets)
