# Types

LJSON utilise des caractères pour déclarer le début d'une donnée.

- 'b' : False
- 'B' : True
- 's' : Suite de valeur booléenne jusqu'à 256 éléments
- 'S' : Suite de valeur booléenne jusqu'à 65'536 éléments
- 'V' : None
- 'n' : Suite de valeur None/null jusqu'à 256 éléments
- 'N' : Suite de valeur None/null jusqu'à 65'536 éléments
- 'p' : P byte
- 'P' : N byte
- 'i' : P int
- 'I' : N int
- 'l' : P Long
- 'L' : N Long
- 'e' : P Extended
- 'E' : N extended
- 'a' : Liste
- 'A' : Liste de taille fixe
- 'f' : Fin de série
- 'd' : Floats
- 't' : Texte latin9
- 'T' : Texte UTF8/custom
- 'o' : dictionnaire/objet de type pair (K:V, K:V, K:V)
- 'O' : dictionnaire/objet de type kvl (Key-Value Lists : S, K,K,K,K, V,V,V,V)