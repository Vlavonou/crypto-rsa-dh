def pgcd(a, b) :
    while b != 0:
        r = a % b
        a = b
        b = r
    return a


def euclide_etendu(a, b):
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
    resultat_pgcd, d = euclide_etendu(e, phi)
    if resultat_pgcd != 1:
        raise ValueError("e n'a pas d'inverse modulo phi")
    return d % phi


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
