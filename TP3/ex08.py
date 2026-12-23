chaine = input("Donner une chaine : ")
caractere = input("Donner un caractère : ")

c = 0

for i in chaine:
    if i == caractere:
        c += 1

print("Nombre d'occurrences :", c)
