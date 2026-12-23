n = int(input("Donner un nombre positif : "))

s = 0

for i in range(1, n):
    if n % i == 0:
        s += i

if n > 0 and s == n:
    print("Nombre parfait")
else:
    print("Nombre non parfait")
