chaine = input("Donner une chaine : ")

chaine = chaine.replace(" ", "").lower()

inverse = ""

for i in range(len(chaine) - 1, -1, -1):
    inverse += chaine[i]

if chaine == inverse:
    print("Palindrome")
else:
    print("Non palindrome")
