def  factorielle(n) :
    resultat = 1

    for i in range(1,n+1) :
        resultat *= i

    return resultat

def est_carre_parfait(nombre) :
   i = 0

   while i * i  <= nombre :
        caree = i * i

        if caree == nombre :
            return True
        i += 1
        return False

print(factorielle(5))
print(est_carre_parfait(50))
