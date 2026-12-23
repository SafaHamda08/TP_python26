print("===== EXERCICE 1 =====")
T=[36.8,37.1,37.5,38.2,37.9,37.4]
    #1.
print(T)
    #2.
print(T[0])
print(T[-1])
    #3.
print(T[2])
    #4.
T.append(37.2)
print(T)
    #5.
T[1]=37.0
print(T)
    #6.
T.remove(38.2)
print(T)
    #7.
print(len(T))
    #8.
print("T moyenne est:",sum(T)/len(T))
    #9.
print(max(T))
print(min(T))
    #10.
for i in T:
    if i>37.5:
        print(i)
print("===== EXERCICE 2 =====")
F= [72, 75, 80, 78, 85, 90, 76, 82] 
    #2.1:
print(F)
    #2.2:
F.append(50)
print(F)
    #2.3:
F.sort()
print(F)
    #2.4:
F.sort(reverse=True)
print(F)
    #2.5:
print(F.count(80))
    #2.6:
for i in F:
    if i==90:
        print("il existe")
    #2.7:
F2=[]
for i in F:
    if i>80:
        F2.append(i)
print(F2)
    #2.8:
m=sum(F)/len(F)
print("la moyenne est",m)
print("===== EXERCICE 3 =====")
equip = ["ECG", "IRM", "Scanner", "Échographe", "Moniteur multiparamétrique"] 
    #3.1:
print(equip)
    #3.2:
equip.append( "Défibrillateur")
print(equip)
    #3.3:
equip.remove("Scanner")
print(equip)
    #3.4:
if "ECG" in equip:
    print("existe")
    #3.5:
for i in equip:
    if len(i)>8 :
        print(i)
    #3.6:
print(len(equip))
    #3.7:
equip2=equip.copy()
print(equip2)
    #3.8:
print(equip)
print(equip2)
print("===== EXERCICE 4 =====")
patient_A = [36.8, 37.2, 37.0, 36.9]
patient_B = [37.1, 38.0, 37.5, 37.3]  
    #4.1
p=patient_A+patient_B
print(p)
    #4.2
m=sum(p)/len(p)
print(m)
    #4.3
print(max(p))
    #4.4
print(min(p))
    #4.5
for i in p:
    if i>37.5:
        print(i)
    #4.6
p2=sorted(p)
print(p2)

