# Choisir avec if et else
age = 18
if age >= 18:
    print("majeur")
else:
    print("mineur")

# Comparer
print(5 == 5, 5 != 3)
print(18 >= 18, 18 > 18)

# Plusieurs cas avec elif

note = 13
if note >= 14:
    print("bien")
elif note >= 10:
    print("passable")
else:
    print("non admis")

# Deux conditions à la fois
note = 13
print(note >= 0 and note <= 20)
print(note < 0 or note > 20)

# Tester autour du seuil
print(17 >= 18)
print(18 >= 18)
print(19 >= 18)


# --------------------------------------------------------------------------
#                 Exercices guidés
# ---------------------------------------------------------------------------

#  1 - Demande un nombre et dis s’il est pair ou impair, avec %. Essaie 0, 7 et -4.
n =int(input("entrez un nombre :"))

if n % 2  == 0 :
    print("est un nombre pair")
else :
    print("est un nombre impair")

# 2 - Reprends le premier exemple avec 17, 18 et 19. Prévois la réponse avant de lancer.
 # 17   entrez un nombre :17   est un nombre impair
 # 18   entrez un nombre :18 est un nombre pair
 # 19   entrez un nombre :19 est un nombre impair

n =int(input("entrez un nombre :"))

if n % 2  == 0 :
    print("est un nombre pair")
else :
    print("est un nombre impair")

# Écris le test note >= 10 avant le test note >= 14. Que donne 16 ? Pourquoi ?
note = 16

if note >= 10 :
    print("admis")
elif note >= 14 :
    print("assez AVEC MONTIONS ")

# Écris la condition « la note est entre 0 et 20 », puis la condition contraire.
note = 13
print(note >= 0 and note <= 20)
print(note < 0 or note > 20)
