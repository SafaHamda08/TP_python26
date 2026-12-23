print("ex1")
service_A = {"P001", "P002", "P003", "P004", "P005"} 
service_B = {"P003", "P004", "P006", "P007"} 
    #1
print(service_A)
    #2
print(service_B)
    #3
s=service_A&service_B
print(s)
    #4
c=service_A-service_B
print(c)
    #5
z=service_B-service_A
print(z)
    #6
d=service_A|service_B
print(d)
    #7
print(len(d))
print("ex2")
ID = ["EQ001","EQ002", "EQ003","EQ002","EQ004","EQ001","EQ005", "EQ003"] 
    #1
E=set(ID)
    #2
print(E)
    #3
print(len(E))
    #4
print(len(ID)==len(E))
    #5
for i in set(ID):
    if ID.count(i)>1:
        print(i)
print("ex3")
groupe_A = {"Python", "C", "SQL", "Git"}
groupe_B = {"Python", "Java", "SQL", "Linux"} 
    #1
d=groupe_A&groupe_B
print(d)
    #2
print(groupe_A)
    #3
print(groupe_B)
    #4
q=groupe_A|groupe_B
print(q)
    #5
print(groupe_A.issuperset(groupe_B))