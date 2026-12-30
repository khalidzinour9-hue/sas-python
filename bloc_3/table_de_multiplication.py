#  Table de multiplication
nbr =int(input("entrez un nbr :"))

res = 1

for i in range(1,11):
    res= nbr * i
    print(nbr , "x" ,i, "=" ,res)