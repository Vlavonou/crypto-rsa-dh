import math
import secrets


from cryptobase.premiers import generer_premier
from cryptobase.premiers import tirage_aleatoire
from cryptobase.maths import pgcd, inverse_modulaire, exponentielle_modulaire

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
    La fonction "choix_e" essaie d'abord e = 65537, puis choisit un exposant e aléatoire premier avec phi si 65537 est plus petit que phi. Pour cela, elle tire un nombre aléatoire à phi 
    en utilisant la fonction "tirage_aleatoire" contenue dans le fichier cryptobase/premiers.py, et vérifie que pgcd(e, phi) = 1.
    Si ce n'est pas le cas, elle tire un autre nombre aléatoire jusqu'à ce qu'elle trouve un e premier avec phi. 
    """
    e = 65537
    while e >= phi or pgcd(e, phi) != 1:
        e = tirage_aleatoire( phi.bit_length() - 1 )
    return e

def chiffrement_rsa(m, e, n):
    """
    La fonction "chiffrement_rsa" chiffre un message m en utilisant l'exposant e et le module n.
    Elle prend en entrée un message m (un entier), un exposant e (un entier) et un module n (un entier),
    et retourne le message chiffré c = m^e mod n.
    """
    if m < 0 or m >= n:
        raise ValueError("Le message doit être compris entre 0 et n-1")
    c = exponentielle_modulaire(m, e, n)
    return c

def dechiffrement_rsa(c, d, n):
    """
    La fonction "dechiffrement_rsa" déchiffre un message chiffré c en utilisant l'exposant d et le module n.
    Elle prend en entrée un message chiffré c (un entier), un exposant d (un entier) et un module n (un entier),
    et retourne le message déchiffré m = c^d mod n.
    """
    if c < 0 or c >= n:
        raise ValueError("Le message chiffré doit être compris entre 0 et n-1")
    m = exponentielle_modulaire(c, d, n)
    return m


def texte_nombre (texte) :
    """
    Cette fonction convertit une chaîne de caractères (texte) en un entier (nombre) en utilisant l'encodage UTF-8.
    Elle prend en entrée une chaîne de caractères (texte) et retourne un entier (nombre)    
    """
    if not isinstance(texte, str):
        raise TypeError("L'entrée doit être une chaîne de caractères (str).")
    texte_octet = texte.encode("utf-8")
    nombre = int.from_bytes(texte_octet, byteorder="big")
    return nombre




def nombre_texte (nombre) :
    """
    Cette fonction convertit un entier (nombre) en une chaîne de caractères (texte) en utilisant l'encodage UTF-8.
    Elle prend en entrée un entier (nombre) et retourne une chaîne de caractères (texte)
    """
    if not isinstance(nombre, int):
        raise TypeError("L'entrée doit être un entier (int).")
    taille = (nombre.bit_length() + 7) // 8
    texte = nombre.to_bytes(taille, byteorder="big")

    return texte.decode("utf-8")


if __name__ == "__main__":
    # Bloc 1 : génération en taille réelle (p et q de 512 bits)
    p = generer_premier(512)
    q = generer_premier(512)
    while p == q:
        q = generer_premier(512)
    n, phi = calculer_n_et_phi(p, q)
    e = choix_e(phi)
    d = inverse_modulaire(e, phi)
    #print("n fait", n.bit_length(), "bits")  # attendu : 1023 ou 1024
    #print("e =", choix_e(phi))               # presque toujours 65537

    # Bloc 2 : petit exemple, où 65537 est trop grand
    #print("e pour phi = 3120 :", choix_e(3120))

    # Bloc 3 : exemple de chiffrement et déchiffrement RSA
    m = texte_nombre("Bonjour, ceci est un test de chiffrement RSA !")
    #print (m)

    # chiffrement avec la clé publique (e, n)
    c = chiffrement_rsa(m, e, n)
    print("Message chiffré :", c)

    # déchiffrement avec la clé privée (d, n)
    m_dechiffre = dechiffrement_rsa(c, d, n)
    print("Message déchiffré :", nombre_texte(m_dechiffre))

     # attendu : "Bonjour, ceci est un test de chiffrement RSA !"