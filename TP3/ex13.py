N = int(input("Donner N : "))

for nombre in range(2, N + 1):
    premier = True

    for i in range(2, nombre):
        if nombre % i == 0:
            premier = False
            break

    if premier:
        print(nombre)