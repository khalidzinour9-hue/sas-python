# Somme de 1 à N
n = int(input("entrez la valeur de n :"))

s = 0
for i in range(1 , n+1) :
    s += i
    
print(s)