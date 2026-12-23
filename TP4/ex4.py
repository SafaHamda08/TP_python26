chaine = input("Donner la chaine principale : ")
motif = input("Donner le motif : ")

trouve = False

for i in range(len(chaine) - len(motif) + 1):
    j = 0

    while j < len(motif) and chaine[i + j] == motif[j]:
        j += 1

    if j == len(motif):
        trouve = True
        print("Motif trouvé à la position", i)
        break

if not trouve:
    print("Motif non trouvé")