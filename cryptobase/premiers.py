"""Génération de grands nombres premiers (étape 1 du projet RSA / Diffie-Hellman).

Principe : on tire un nombre impair au hasard, on teste s'il est premier
avec l'algorithme de Miller-Rabin, et on recommence jusqu'à réussir.

Lancement, depuis la racine du projet :
    py -m cryptobase.premiers
"""
import secrets 
import math

def verification_premier (n):
    """ La première fonction "Verification_premier" dit si n est premier en essayant les diviseurs un par un.

    Méthode exacte mais beaucoup trop lente pour de grands nombres.
    Cette fonction sert juste de référence pour contrôler Miller-Rabin.

    Paramètre : n, un entier.
    Retour : True si n est premier, False sinon.

    """
    if n < 2:
        return False
    for i in range(2, math.isqrt(n) + 1):
        if n % i == 0:
            return False
    return True


def decomposer_puissance_de_2(n):
    """ La fonction "decomoser_puissance_de_2"  écrit n - 1 sous la forme 2^s * d, avec d impair et s le nombre de divisions par 2 éffectuées.

    Exemple : n = 41, donc n - 1 = 40 = 2 * 2 * 2 * 5 = 2^3 * 5, d'où s = 3 et d = 5.

    Paramètre : n, un entier strictement supérieur à 1.
    Retour : le couple (s, d).

    """
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    return s, d


def un_tour(a, n, s, d):
    """ La fonction "un_tour" fait un tour de Miller-Rabin avec le témoin a.

    Si n est premier, alors soit a^d vaut 1 ou n-1 (modulo n), soit n-1
    apparaît en élevant ce résultat au carré plusieurs fois.

    Paramètres :
        a    : témoin, entre 2 et n - 2
        n    : nombre impair à tester
        s, d : décomposition n - 1 = 2^s * d

    Retour :
        False : n est composé, c'est certain.
        True  : n passe ce tour (ce n'est pas encore une preuve).
    """
    x =  pow(a, d, n) # a^d modulo n.
    if x ==1 or x == n-1:
        return True
    for i in range(1, s):
        x = pow(x, 2, n)
        if x == n-1:
            return True
    return False


def miller_rabin(n, tours=40):
    """Test de primalité probabiliste de Miller-Rabin.

    Paramètres :
        n     : entier à tester
        tours : nombre de témoins essayés (40 par défaut)

    Retour :
        False : n n'est pas premier (certain).
        True  : n est probablement premier. Le risque qu'un composé
                soit accepté est au plus de 1 sur 4^tours.
    """   
    if n < 2 :
        return False
    if n == 2 or n == 3:
        return True
    if n % 2 == 0:
        return False
    s, d = decomposer_puissance_de_2(n)
    for i in range(tours):
        a = secrets.randbelow(n - 3) + 2
        if un_tour(a, n, s, d) == False:
            return False
    return True

    
def tirage_aleatoire(bits):
    """ La fonction "tirage_aleatoire" tire un nombre impair d'exactement `bits` bits et fait en sorte que le premier et le
    dernier bits soient fixés à 1.

    Paramètre : bits, la taille voulue (au moins 2).
    Retour : un entier aléatoire, pas forcément premier.
    """
    n = secrets.randbits(bits) | (1 << (bits -1)) | 1
    return n

def generer_premier(bits):
    """ La fonction "generer_premier" génère un nombre probablement premier de `bits` bits.

    Paramètre : bits, la taille voulue (au moins 2).
    Retour : un entier qui a passé le test de Miller-Rabin.
    """
    n = tirage_aleatoire(bits)
    while not miller_rabin(n):
        n = tirage_aleatoire(bits)
    return n

if __name__ == "__main__":
    
    p = generer_premier(512)
    q = generer_premier(512)
    while p == q:
        q = generer_premier(512)
    print (p, "et", q)
    print(p.bit_length(), "bits et", q.bit_length(), "bits")
    

    #print (verification_premier(479))


    """
    for n in range(10001):
        if miller_rabin(n) != verification_premier(n):
            print("Désaccord pour", n)
            erreurs += 1
    print("Nombre de désaccords :", erreurs)
    """
    