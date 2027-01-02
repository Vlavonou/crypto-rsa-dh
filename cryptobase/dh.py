import secrets 
from cryptobase.premiers import generer_premier, miller_rabin
from cryptobase.maths import exponentielle_modulaire

def choix_p_g (bits) :
    """
    La fonction choix permet de choisir le nombre premier p = 2q + 1 (premier sûr) et la base g
    """
    q = generer_premier (bits)
    p = ( 2 * q ) + 1

    while not miller_rabin(p):
        q = generer_premier(bits)
        p = (2 * q) + 1
    """Pour choisir g, il faut trouver un h compris entre 2 et p-2, de sorte à ce que le reste de la division de h^2 par 
    p soit égale à g.
    """
    h = secrets.randbelow(p - 3) + 2
    g = exponentielle_modulaire(h, 2, p)

    return p, g


def generer_cles (p, g) :
    """
    Cette fonction génère une clé privée et une clé publique pour le protocole Diffie-Hellman.
    Elle prend en entrée deux entiers p et g, où p est un nombre premier et g est une base génératrice du groupe multiplicatif modulo p.
    Elle retourne un tuple (cle_privee, cle_publique) où cle_privee est un entier aléatoire compris entre 2 et (p-1)/2, et cle_publique est le résultat de g élevé à la puissance cle_privee modulo p.
    """
    q = (p - 1) // 2
    cle_privee = secrets.randbelow(q - 2) + 2
    cle_publique = exponentielle_modulaire(g, cle_privee, p)

    return cle_privee, cle_publique
    


def calculer_secret (ma_cle_privee, cle_publique, p) :
    q = (p - 1)//2
    controle = exponentielle_modulaire(cle_publique, q, p)
    if cle_publique < 2 or cle_publique > (p -2) or controle != 1:
        raise ValueError("Cette clé ne peut pas être accepter")
    cle_secret = exponentielle_modulaire(cle_publique, ma_cle_privee, p)
    return cle_secret







if __name__ == "__main__":
    p, g = choix_p_g(128)
    q = (p - 1) // 2

    print("p =", p)
    print("g =", g)

    # p fait un bit de plus que q
    print("Taille de p :", p.bit_length())  # attendu : 129

    # p est un premier sûr : p et q sont premiers
    print("p premier :", miller_rabin(p))   # attendu : True
    print("q premier :", miller_rabin(q))   # attendu : True

    # g est d'ordre q
    print("g différent de 1 :", g != 1)     # attendu : True
    print("g^q mod p = 1 :", exponentielle_modulaire(g, q, p) == 1)  # attendu : True

    a, A = generer_cles(p, g)
    print("Clé privée a :", a)
    print("Clé publique A :", A)

    print(calculer_secret(6, 6, 23))
    print(calculer_secret(9, 18, 23))

    """
    # clés qui doivent être refusées
    for mauvaise in [0, 1, 22, 5]:
        try:
            calculer_secret(6, mauvaise, 23)
            print("PROBLÈME, clé acceptée :", mauvaise)
        except ValueError:
            print("Clé refusée :", mauvaise)

    # 1000 échanges aléatoires
    p, g = choix_p_g(128)
    for i in range(1000):
        a, A = generer_cles(p, g)
        b, B = generer_cles(p, g)
        assert calculer_secret(a, B, p) == calculer_secret(b, A, p)
    print("1000 échanges réussis")
    """

