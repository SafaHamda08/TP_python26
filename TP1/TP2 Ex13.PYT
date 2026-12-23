quantite = int(input("Donner la quantite : "))
prix = float(input("Donner le prix unitaire : "))

total = quantite * prix
reduction = total * 15 / 100
final = total - reduction

print("Prix avant reduction :", total)
print("Montant de reduction :", reduction)
print("Prix final :", final)
