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


def exponentielle_modulaire(base, exposant, modulo): #https://www.youtube.com/watch?v=8r4-5k-o1QE&t=221s
    if exposant == 0 :
        return 1 % modulo
    C = base % modulo
    i = 1
    binaire = format(exposant, 'b')

    while i < len(binaire) :
        if binaire[i] == '1' :
            C = ((C**2) * base ) % modulo
        else :
            C = (C**2) % modulo
        i = i + 1
    return C

if __name__ == "__main__":
    # Bloc 1 : génération en taille réelle (p et q de 512 bits)
    p = generer_premier(512)
    q = generer_premier(512)
    while p == q:
        q = generer_premier(512)
    n, phi = calculer_n_et_phi(p, q)
    print("n fait", n.bit_length(), "bits")  # attendu : 1023 ou 1024
    print("e =", choix_e(phi))               # presque toujours 65537

    # Bloc 2 : petit exemple, où 65537 est trop grand
    print("e pour phi = 3120 :", choix_e(3120))