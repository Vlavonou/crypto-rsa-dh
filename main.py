from cryptobase.premiers import generer_premier
from cryptobase.rsa import calculer_n_et_phi, choix_e, chiffrement_rsa, dechiffrement_rsa, texte_nombre, nombre_texte
from cryptobase.maths import exponentielle_modulaire, inverse_modulaire
from cryptobase.dh import choix_p_g, generer_cles, calculer_secret


def demo_rsa():

    print("======== Démonstration RSA ====")
    print("Alice fabrique ses clés...")

    p = generer_premier(512)
    q = generer_premier(512)

    while p == q:
        q = generer_premier(512)
    n, phi = calculer_n_et_phi(p, q)
    e = choix_e(phi)
    d = inverse_modulaire(e, phi)

    print("Clé publique d'Alice : e =", e, ", n =", n)

    message = input("Bob, écris ton message : ")

    # Ordre de chiffrement : texte -> nombre -> message_chiffre
    message_chiffre = chiffrement_rsa(texte_nombre(message), e, n)
    print("Voici le message chiffré qui sera envoyé :", message_chiffre)

    # Ordre de déchiffrement : message_chiffre -> nombre -> texte
    message_dechiffre = nombre_texte(dechiffrement_rsa(message_chiffre, d, n))
    print("Alice reçoit le message chiffré et le déchiffre :", message_dechiffre)

    if message_dechiffre == message:
        print("Les deux messages sont identiques.")
    else:
        print("Erreur : les messages sont différents.")


def demo_dh():

    print("======== Démonstration Diffie-Hellman ====")
    print("Alice et Bob choisissent un nombre premier p et une base g ...")

    p, g = choix_p_g(128)
    print("Paramètres publics : p =", p, ", g =", g)

    print("Génération des clés d'Alice ...")
    cle_privee_Alice, cle_publique_Alice = generer_cles(p, g)
    print("Alice envoie A (sa clé publique) :", cle_publique_Alice)

    print("Génération des clés de Bob ...")
    cle_privee_Bob, cle_publique_Bob = generer_cles(p, g)
    print("Bob envoie B (sa clé publique) :", cle_publique_Bob)

    print("Alice calcule la clé secrète de son côté ...")
    cle_secrete_Alice = calculer_secret(cle_privee_Alice, cle_publique_Bob, p)

    print("Bob calcule la clé secrète de son côté ...")
    cle_secrete_Bob = calculer_secret(cle_privee_Bob, cle_publique_Alice, p)

    if cle_secrete_Alice == cle_secrete_Bob:
        print("Les deux clés secrètes sont identiques.")
    else:
        print("Erreur : les deux clés secrètes sont différentes.")


if __name__ == "__main__":
    #demo_rsa()
    demo_dh()
