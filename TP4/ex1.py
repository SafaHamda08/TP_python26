# Question 1
n = int(input("Donner un nombre positif : "))
s = 0

for i in range(1, n):
    if n % i == 0:
        s += i

if s == n and n > 0:
    print(n, "est parfait")
else:
    print(n, "n'est pas parfait")


# Question 2
N = int(input("Donner N : "))

for nombre in range(1, N + 1):
    s = 0
    for i in range(1, nombre):
        if nombre % i == 0:
            s += i

    if s == nombre:
        print(nombre)