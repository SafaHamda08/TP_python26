X = int(input("Donner X : "))
N = int(input("Donner N : "))

P = 1

for i in range(N):
    P *= X

print("La puissance est :", P)
