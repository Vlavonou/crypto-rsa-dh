import secrets 
import math

def verification_premier (n):
    if n < 2:
        return False
    for i in range(2, math.isqrt(n) + 1):
        if n % i == 0:
            return False
    return True

#nombre = int(input("Entre un nombre : "))
#print(verification_premier(nombre))

def tirage_aleatoire(bits):
    n = secrets.randbits(bits) | (1 << (bits -1)) | 1
    return n

def generer_premier(bits):
    n = tirage_aleatoire(bits)
    while not verification_premier(n):
        n = tirage_aleatoire(bits)
    return n


while p == q:
    q = generer_premier(16)
    
if __name__ == "__main__":
    p = generer_premier(16)
    q = generer_premier(16)
    print (p, "et", q)