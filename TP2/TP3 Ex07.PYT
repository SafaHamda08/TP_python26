nom1=input("saisir le nom1:")
age1=int(input("saisir l'age1:"))

nom2=input("saisir le nom2:")
age2=int(input("saisir l'age2:"))

nom3=input("saisir le nom3:")
age3=int(input("saisir l'age3:"))
if age1>age2 and age1>age3:
    print("la personne la plus agee est",nom1)
elif age2>age1 and age2>age3:
    print("la personne la plus agee est",nom2)
else:
    print("la personne la plus agee est",nom3)
