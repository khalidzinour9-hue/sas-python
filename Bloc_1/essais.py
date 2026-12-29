#   Une variable garde une valeur
prenom = "Lina"
age = 22
print(prenom, age)
age = 23
print(prenom, age)
# --------------------------------------------------------------
# Le type change tout
print("7" + "3")            # deux textes : ils se collent
print(int("7") + int("3"))  # deux nombres : ils s’additionnent
print(float("12.5") + 1)
# -------------------------------------------------------------
# Demander une valeur
age = int(input("Ton âge : "))
print(age + 1)

# ---------------------------------------------------------------
# Calculer / , // , %  ,  **  , math
import math
print(17 / 5, 17 // 5, 17 % 5)
print(3 ** 2, math.sqrt(9))

# ------------------------------------------------------------------
# Afficher proprement
prix = 12.5
print(f"Prix : {prix:.2f} DH")

#------------------------------------------------------------------------
#  Exercices guidés

# Quel est le type de 12, de "12" et de 12.5 ? Réponds d’abord, puis vérifie avec type().

a = 12
b = "12"
c = 12.5

print(type(a))
print(type(b))
print(type(c))

# Demande un nombre et affiche son double. Fais-le d’abord sans int(). Que se passe-t-il ?
n =input("entrez un nombre :")
print(n*2)


# a vaut 1 et b vaut 2. Échange leurs valeurs. Explique d’abord à voix haute, puis écris le code.
n1 = 45
n2 = 33

d =n1
n1 = n2
n2 = d

print(n1)
print(n2)

