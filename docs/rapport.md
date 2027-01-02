## Preuve de la correction de RSA
 
### Ce qu'on veut montrer
 
Déchiffrer un message chiffré redonne le message de départ :
 
**(m^e)^d ≡ m [n]** pour tout m tel que 0 ≤ m < n.
 
### Hypothèses
 
- p et q sont deux nombres premiers distincts ;
- n = p × q et φ(n) = (p − 1)(q − 1) ;
- e × d ≡ 1 [φ(n)].
 
### Rappels
 
**Petit théorème de Fermat.** Si p est premier et ne divise pas a, alors a^(p−1) ≡ 1 [p].
 
**Théorème des restes chinois (cas utile ici).** Si p et q sont premiers entre eux, et si x ≡ a [p] et x ≡ a [q], alors x ≡ a [p × q].
 
En effet, p et q divisent tous les deux x − a. Comme ils sont premiers entre eux, leur produit divise aussi x − a.
 
### Démonstration
 
Puisque e × d ≡ 1 [φ(n)], il existe un entier k ≥ 0 tel que :
 
e × d = 1 + k(p − 1)(q − 1)
 
**Étape 1 : modulo p.** Il y a deux cas.
 
- *Si p divise m* : m ≡ 0 [p], donc m^(ed) ≡ 0 ≡ m [p].
- *Si p ne divise pas m* : d'après Fermat, m^(p−1) ≡ 1 [p]. Donc :
 
  m^(ed) = m × (m^(p−1))^(k(q−1)) ≡ m × 1 ≡ m [p]
 
Dans les deux cas, **m^(ed) ≡ m [p]**.
 
**Étape 2 : modulo q.** Le même raisonnement, en échangeant les rôles de p et q, donne **m^(ed) ≡ m [q]**.
 
**Étape 3 : on recolle.** p et q sont premiers distincts, donc premiers entre eux. D'après le théorème des restes chinois :
 
**m^(ed) ≡ m [n]**
 
### Conclusion
 
Le chiffré est c ≡ m^e [n]. Donc c^d ≡ (m^e)^d = m^(ed) ≡ m [n].
 
Comme 0 ≤ m < n, le reste de c^d dans la division par n est exactement m. Le déchiffrement est donc correct.
 
C'est aussi pour cela que le programme refuse un message m ≥ n : on ne retrouverait que son reste modulo n.
 
### Exemple
 
p = 61, q = 53, n = 3233, φ(n) = 3120, e = 17, d = 2753.
 
e × d = 46 801 = 1 + 15 × 3120, donc k = 15.
 
Pour m = 65 : c ≡ 65^17 ≡ 2790 [3233], puis 2790^2753 ≡ 65 [3233].
 