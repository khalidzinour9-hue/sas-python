#  Écrire une fonction

def double(x):
    return x * 2

print(double(4))
print(double(10) + 1)

#  print ou return ?

def double_affiche(x):
    print(x * 2)

def double(x):
    return x * 2

a = double_affiche(4)
b = double(4)
print("a =", a)
print("b =", b, "et b + 1 =", b + 1)  

#  Renvoyer deux valeurs
def prix_et_remise(prix):
    return prix, prix * 0.2

prix, remise = prix_et_remise(100)
print(prix, remise)

# Vérifier avec assert
def double(x):
    return x * 2

assert double(0) == 0
assert double(4) == 8
assert double(-1) == -2
print("tout va bien")

# --------------------------------------------------------------------------
#                            Exercices guidés
# ----------------------------------------------------------------------------------
# Dans le deuxième exemple, pourquoi a vaut None ? Explique-le avec tes mots.

# sans return  et avec print la fonction   affichger None

#  Change un assert pour qu’il soit faux, lance le programme et lis le message en partant de la dernière ligne.
# on changer    assert de    assert double(4) == 13  il afficher  # AssertionError #

#  Transforme ton challenge « Mention d’une note » en fonction mention(note) qui renvoie un texte.

def mention(note):

    if note < 0 or note > 20:
        return "Note invalide"

    elif note >= 16:
        return "Très bien"

    elif note >= 14:
        return "Bien"

    elif note >= 12:
        return "Assez bien"

    elif note >= 10:
        return "Passable"

    else:
        return "Non admis"


note = float(input("Note sur 20 : "))

resultat = mention(note)

print(resultat)

# ----------------------------------
# -------------------------------------------------------