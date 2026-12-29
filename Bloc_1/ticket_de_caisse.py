# ENTRE LES INFORMATIONS 
article =input("entrez l’article :")

prix =float(input("entrez  le prix :"))

quantitie =int(input("entrez la quantitie :"))

remise =float(input("entrez la remise  : "))

# calculer   total 
total =prix * quantitie 

# calculer remise
remise = total * remise/ 100 

# calculer  prix a payer
payer = total - remise

#  affichage
print(f"Total   :{total:.2f}  DH ")
print(f"Remise  :{remise:.2f} DH")
print(f"À payer :{payer:.2f} DH ")
            