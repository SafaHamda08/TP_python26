
a = float(input("Donner a : "))
b = float(input("Donner b : "))
c = float(input("Donner c : "))

if a == 0:
    if b == 0:
        if c == 0:
            print("Infinite solutions")
        else:
            print("No solution")
    else:
        x = -c / b
        print("Solution :", x)

else:
    delta = b**2 - 4*a*c

    if delta > 0:
        x1 = (-b - delta**0.5) / (2*a)
        x2 = (-b + delta**0.5) / (2*a)
        print("Deux solutions :", x1, x2)

    elif delta == 0:
        x = -b / (2*a)
        print("Une solution double :", x)

    else:
        print("Aucune solution dans R")
