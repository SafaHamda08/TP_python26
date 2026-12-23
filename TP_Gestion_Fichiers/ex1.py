f=open("etudiants.txt","w")
f.write("\n Nom : Sara\n Age : 19\n Filiere : Informatique")
        
f.close()
f=open("etudiants.txt","r")
print(f.read())
f.close()

f=open("etudiants.txt","a")
f.write("\nNote:16")
f.close()
