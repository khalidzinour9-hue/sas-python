
secret = 37
essais = 0

while True:
    n = int(input("entrez :"))

    essais += 1

    if n < secret:
        print("trop petit")

    elif n > secret:
        print("trop grand")

    else:
        if essais == 1:
            print("1 essai")
        else:
            print(f"{essais} essais")
        break
