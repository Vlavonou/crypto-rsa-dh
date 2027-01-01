def pgcd(a, b) :
    """
    Cette fonction calcule le plus grand commun diviseur (pgcd) de deux entiers a et b en utilisant l'algorithme d'Euclide.
    Elle prend en entrée deux entiers a et b, et retourne le pgcd de a
    """
    while b != 0:
        r = a % b
        a = b
        b = r
    return a


def euclide_etendu(a, b):
    """
    Cette fonction implémente l'algorithme d'Euclide étendu pour calculer le pgcd de 
    deux entiers a et b, ainsi que les coefficients de Bézout associés.
    Elle prend en entrée deux entiers a et b, et retourne un tuple (pgcd, u) 
    où pgcd est le plus grand commun diviseur de a et b, et u est le coefficient de Bézout associé à a.
    """
    u_a = 1
    u_b = 0

    while b != 0:
        q = a // b

        reste = a - q * b
        nouveau_u = u_a - q * u_b

        a = b
        b = reste

        u_a = u_b
        u_b = nouveau_u

    return a, u_a  # vu que le a est le dernier reste obtenu avant que b devienne nul, c'est le pgcd(a, b). Le u_a est le coefficient de Bézout associé à a.


def inverse_modulaire(e, phi):
    """
     Cette fonction calcule l'inverse modulaire de e modulo phi en utilisant l'algorithme d'Euclide étendu.
     Elle prend en entrée deux entiers e et phi, et retourne l'inverse modulaire de e modulo phi. 
     Si e n'a pas d'inverse modulo phi, elle lève une exception ValueError.
    """
    resultat_pgcd, d = euclide_etendu(e, phi)
    if resultat_pgcd != 1:
        raise ValueError("e n'a pas d'inverse modulo phi")
    return d % phi

    
def exponentielle_modulaire(base, exposant, modulo): #https://www.youtube.com/watch?v=8r4-5k-o1QE&t=221s
    """
    Cette fonction calcule l'exponentiation modulaire de base à la puissance exposant modulo modulo en utilisant l'algorithme d'exponentiation rapide.
    Elle prend en entrée trois entiers base, exposant et modulo, et retourne le résultat de base^exposant mod modulo.
    """
    if exposant == 0 :
        return 1 % modulo
    resultat = base % modulo
    i = 1
    binaire = format(exposant, 'b')

    while i < len(binaire) :
        if binaire[i] == '1' :
            resultat = ((resultat**2) * base ) % modulo
        else :
            resultat = (resultat**2) % modulo
        i = i + 1
    return resultat

if __name__ == "__main__":
    # Bloc 1 : exemple connu d'Euclide étendu et de l'inverse
    print(euclide_etendu(17, 3120))     # attendu : (1, -367)
    print(inverse_modulaire(17, 3120))  # attendu : 2753

    # Bloc 2 : pgcd comparé à math.gcd sur 10 000 couples aléatoires
    erreurs = 0
    for i in range(10000):
        a = secrets.randbelow(100000) + 1
        b = secrets.randbelow(100000) + 1
        if pgcd(a, b) != math.gcd(a, b):
            erreurs += 1
    print("Désaccords pgcd :", erreurs)

    # Bloc 3 : exponentiation comparée à pow sur 10 000 tirages
    erreurs = 0
    for i in range(10000):
        b = secrets.randbelow(100000)
        e = secrets.randbelow(100000)
        m = secrets.randbelow(100000) + 1  # le modulo ne doit pas valoir 0
        if exponentielle_modulaire(b, e, m) != pow(b, e, m):
            erreurs += 1
    print("Désaccords exponentiation :", erreurs)
