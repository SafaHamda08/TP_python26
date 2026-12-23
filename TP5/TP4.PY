print("ex1")
patient={"id": "P001","nom": "Ahmed","age": 25,"taille": 1.75,"poids": 70.5, "groupe_sanguin": "O+"}
    #1
print(patient)
    #2
print(patient["nom"])
    #3
print(patient["age"])
    #4
print(patient["groupe_sanguin"])
    #5
patient["poids"]=72.0
print(patient)
    #6
patient["sexe"]="M"
print(patient)
    #7
del patient["taille"]
print(patient)
    #8
print(patient.keys())
    #9
print(patient.values())
    #10
for i, j in patient.items():
    print(i,j)
print("ex2")
equipements = {"ECG001": "Fonctionnel","IRM001": "En maintenance","SCN001": "Fonctionnel","ECH001": "Hors service"} 
    #1
print(equipements)
    #2
print(equipements["IRM001"])
    #3
equipements["DEF001"]="Fonctionnel"
print(equipements)
    #4
equipements["ECH001"]="En maintenance"
print(equipements)
    #5
del equipements["SCN001"]
print(equipements)
    #6
for i in equipements.values():
    if i=="Fonctionnel":
        print(i)
    #7
print(len(equipements))
    #8
c=0
for i in equipements.values():
    if i=="Fonctionnel":
        c=c+1
print(c)
print("ex3")
constantes = {"temperature": 37.2, "frequence_cardiaque": 78,    "frequence_respiratoire": 16,    "saturation_oxygene": 98} 
    #1
print(constantes)
    #2
print(constantes["temperature"])
    #3
constantes["frequence_cardiaque"]=82
print(constantes)
    #4
constantes[ "pression_arterielle"]=120
print(constantes)
    #5
print(constantes.items())
    #6
s=37.2+82+16+98+120
m=s/5
print(m)
    #7
constantes=["temperature", "frequence_cardiaque",    "frequence_respiratoire", "saturation_oxygene"]
print(constantes)
print("ex4")
patients = {    "P001": {        "nom": "Ahmed",        "age": 25,        "temperature": 37.1    },   "P002" :{"nom": "Sara",        "age": 30,        "temperature": 36.8    },    "P003": {             "nom": "Youssef",        "age": 40,        "temperature": 37.5    }} 
    #1
for code, infos in patients.items():
    print(code, infos)
    #2
print(patients["P002"]["nom"])
    #3
print(patients["P003"]["temperature"])
    #4
patients["P004"] = {
    "nom": "Salma",
    "age": 22,
    "temperature": 37.2}
print(patients)
    #5
patients["P001"]["age"] = 26
    #6
s = 0
for infos in patients.values():
    s = s + infos["temperature"]

m = s / len(patients)
print(m)  
    #7
for code, infos in patients.items():
    if infos["temperature"] > 37.0:
        print(code, infos["nom"])
    #8
print(len(patients))