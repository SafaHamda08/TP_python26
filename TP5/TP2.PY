print("ex1")
patient = ("P001", "Ahmed", 25, 1.75, 70.5) 
    #1
print(patient)
    #2
print(patient[0])
    #3
print(patient[1])
    #4
print(patient[2])
    #5
print(patient[3],patient[4])
    #6
print(len(patient))
    #7
if "Ahmed" in patient:
    print("existe")
    #8
#print(patient[2]=50)
print("ex2")
resultat = ("ECG001", "Patient A", 78, "Normal") 
    #1
a,b,c,d=resultat
    #2
print(a)
print(b)
print(c)
print(d)
    #3
a,b=b,a
print(a)
print(b)
    #4
r1=(b,c,d)
print(r1)
    #5
dm=("26/11/2026",)
print(r1+dm)
print("ex3")
appareil_1 = (72, 75, 78, 80)
appareil_2 = (74, 76, 79, 82) 
    #1
print(appareil_1==appareil_2)
    #2
appareil=appareil_1+appareil_2
print(appareil)
    #3
print(appareil_1)
print(appareil_2)
    #4
m1=sum(appareil_1)/len(appareil_2)
print(m1)
m2=sum(appareil_2)/len(appareil_2)
print(m2)
    #5
if m1>m2:
    print(appareil_1)
else:
    print(appareil_2)