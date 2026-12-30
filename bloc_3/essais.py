# Répéter avec for
for n in range(1, 4):
    print("tour", n)

# Calculer un total
total = 0
for n in range(1, 4):
    total = total + n
    print("tour", n, "total", total)

# Répéter avec while
n = 1
while n <= 3:
    n = n + 1
print("n à la sortie :", n)

# Sauter un tour ou sortir
for n in range(1, 8):
    if n == 3:
        continue
    if n == 6:
        break
    print(n) 

# --------------------------------------------------------------
#                     Exercices guidés
# ------------------------------------------------------------------
# Pour l’exemple du total, écris sur papier la valeur de n et de total à chaque tour, avant de lancer le code.
# tour 1   total 1
# tour 2  total  3
# tour 3  total  6
# tour 4  total  10

total = 0
for n in range(1, 4):
    total = total + n
    print("tour", n, "total", total) 

# Dans l’exemple du while, enlève n = n + 1. Que va-t-il se passer ? Essaie, puis arrête le programme avec Ctrl+C.
n = 1
while n <= 3:
    
    print("n à la sortie :", n)  # boucle infinie  
#  De 1 à 10 : saute 4 avec continue et arrête-toi à 8 avec break. Écris ce qui va s’afficher avant de lancer.
for n in range(1, 10):
    if n == 4:
        continue  # soute 4 
    if n == 8:
        break  #  arrete 7
    print(n) 
#  Avec while True, demande un mot encore et encore, jusqu’à ce que l’on tape « stop ». Sors avec break.

while  True :
    mot =input("entrez le mot correspend : ")

    if mot =="stop" :
        break
    print("bien",mot)

print("sortie de programme")