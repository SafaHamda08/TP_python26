n = int(input("Donner un nombre positif : "))

temp = n
s = 0

while temp > 0:
    chiffre = temp % 10

    fact = 1
    for i in range(1, chiffre + 1):
        fact *= i

    s += fact
    temp //= 10

if n >= 0 and s == n:
    print("Nombre fort")
else:
    print("Nombre non fort")