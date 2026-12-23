# TP1-ex1
q=float(input("saisir la quantite d'ADN:"))
v=float(input("entrer le volume de solution:"))
c=q/v
print("le resultat de la concentration est :",c)

#ex2
A=int(input("entrer le nbr A:"))
T=int(input("entrer le nbr T:"))
C=int(input("entrer le nbr C:"))
G=int(input("entrer le nbr G:"))
M=(A*313)+(T*304)+(C*289)+(G*329)
print("la masse totale est:",M)

#ex3
A=int(input("entrer le nbr A:"))
T=int(input("entrer le nbr T:"))
C=int(input("entrer le nbr C:"))
G=int(input("entrer le nbr G:"))
GC=((G+C)/(A+T+C+G))*100
print("le pourcentage est:",GC)
