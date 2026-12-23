n = int(input("Donner un entier : "))

n = abs(n)
c = 0

if n == 0:
    c = 1
else:
    while n > 0:
        c += 1
        n //= 10

print("Nombre de chiffres :", c)
