# Signe d’un produit
n1 =int(input())
n2 =int(input())

if n1 == 0 or n2 == 0 :
    print("multiplication est null")
elif (n1 > 0  and n2 > 0) or (n1 < 0 and n2 < 0) :
    print("la multiplication est positif")
else :
    print("négatif")