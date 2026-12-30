import math
import secrets


from cryptobase.premiers import generer_premier
from cryptobase.premiers import tirage_aleatoire
from cryptobase.maths import pgcd


def calculer_n_et_phi(p, q):
    """
    La fonction "calculer_n_et_phi" calcule n et phi à partir de deux nombres premiers p et q.
    Elle prend en entrée deux nombres premiers p et q générés par la fonction "generer_premier" contenu dans le fichier cryptobase/premiers.py,
    et retourne n = p * q et phi = (p - 1) * (q - 1). 
    """
    if p == q :
        raise ValueError("p et q doivent être différents")
    n = p * q
    phi =  (p - 1 ) * (q - 1)
    return n, phi


def choix_e(phi) :
    """
    La fonction "choix_e" choisit un exposant e aléatoire premier avec phi. Pour cela, elle tire un nombre aléatoire à phi 
    en utilisant la fonction "tirage_aleatoire" contenue dans le fichier cryptobase/premiers.py, et vérifie que pgcd(e, phi) = 1.
    Si ce n'est pas le cas, elle tire un autre nombre aléatoire jusqu'à ce qu'elle trouve un e premier avec phi. 
    """
    e = 65537
    while e >= phi or pgcd(e, phi) != 1:
        e = tirage_aleatoire( phi.bit_length() - 1 )
    return e


if __name__ == "__main__":
    """p = generer_premier(512)
    q = generer_premier(512)
    while p == q:
        q = generer_premier(512)
    n, phi = calculer_n_et_phi(p, q)
    print ("p =", p)
    print ("q =", q)
    print ("n =", n)
    print ("phi =", phi)"""
    print(choix_e(3120))
    erreurs = 0
    for i in range(10000):
        a = secrets.randbelow(100000) + 1
        b = secrets.randbelow(100000) + 1
        if pgcd(a, b) != math.gcd(a, b):
            erreurs += 1
    print("Désaccords :", erreurs)