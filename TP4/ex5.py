# Question 1
n = int(input("Donner un nombre positif : "))

temp = n
nb_chiffres = len(str(n))
s = 0

while temp > 0:
    chiffre = temp % 10
    s += chiffre ** nb_chiffres
    temp //= 10

if s == n and n >= 0:
    print(n, "est un nombre d'Armstrong")
else:
    print(n, "n'est pas un nombre d'Armstrong")


# Question 2
N = int(input("Donner N : "))

for nombre in range(1, N + 1):
    temp = nombre
    nb_chiffres = len(str(nombre))
    s = 0

    while temp > 0:
        chiffre = temp % 10
        s += chiffre ** nb_chiffres
        temp //= 10

    if s == nombre:
        print(nombre)