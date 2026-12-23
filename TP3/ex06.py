chaine = input("Donner une chaine : ")

inverse = ""

for i in range(len(chaine) - 1, -1, -1):
    inverse += chaine[i]

print("Chaine inversée :", inverse)
