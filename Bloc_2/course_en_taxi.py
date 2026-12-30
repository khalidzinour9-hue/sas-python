# Course en taxi
prix =float(input("Prix au compteur : "))
heure =int(input("Heure (0 à 23) :"))

if prix < 0 or heure < 0 or heure > 23:
    print("erreur")

elif heure >= 20 or heure < 6:
    prix_payer = prix * 1.5
    print(f"a payer : {prix_payer:.2f} DH")

else:
    print(f"a  payer : {prix:.2f} DH")
    print(f"a payer : {prix:.2f} DH")
