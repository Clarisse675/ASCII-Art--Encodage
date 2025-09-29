#### Imports et définition des variables globales
"""module principal du programme"""
# Mandatory for the recursive solution to work on large inputs
import sys
sys.setrecursionlimit(2000)


#### Fonctions secondaires


def artcode_i(s):
    """
    retourne la liste de tuples encodant une chaîne de caractères passée en argument
    selon un algorithme itératif
    Args:
        s (str): la chaîne de caractères à encoder
    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    # votre code ici
    c = [s[0]]
    o = [1]
    for cara in s[1:]:
        if cara == c[-1]:
            o[-1] += 1
        else:
            c.append(cara)
            o.append(1)
        return list(zip(c, o))


def artcode_r(s):
    """
    retourne la liste de tuples encodant une chaîne de caractères passée en argument
    selon un algorithme récursif
    Args:
        s (str): la chaîne de caractères à encoder
    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    # votre code ici
    # cas de base
    if s == "":
        return []
    if len(s) == 1:
        return [(s[0], 1)]
    # recherche nombre de caractères identiques au premier
    n = 1
    while n < len(s) and s[0] == s[n]:
        n += 1
    return [(s[0], n)] + artcode_r(s[n:])

#### Fonction principale

def main():
    """
fonction principale exécutée lorsque le script est lancé directement
(permet de tester les fonctions implémentées ci-dessus)
"""
    print(artcode_i('MMMMaaacXolloMM'))
    print(artcode_r('MMMMaaacXolloMM'))

if __name__ == "__main__":
    main()
