f=open("gestion.txt","w")
f.write("\nnom:sara,age:19,note:16\nnom:ali,age:20,note:14")
f.close()

f=open("gestion.txt","r")
print(f.read())
f.seek(0)
print(f.readline())
print(f.tell())
f.close()

f=open("gestion.txt","a")

f.write("\nnom:youssef,age:21,note:17")
f.close()

f=open("gestion.txt","r+")
f.seek(0)
f.write("ETUDIANTS")
f.close()