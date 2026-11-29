E = [ "ECG", "IRM", "Scanner", "Échographe", "Moniteur multiparamétrique"]
E.append("Défibrillateur")
E.remove("Scanner")
print(E)
x= E.count("ECG")
if x!=0:
    print('"ECG" existe dans la liste.')
else:
    print('"ECG"'"n'existe pas  dans la liste.")
print("les équipements dont le nom contient plus de 8 caractères:")
for i in E:
    s=0
    for j in i:
        s+=1
        if 8<s<=9:
           print('*', i)
print("'le nombre total d'équipements:", len(E))
L= E.copy()
print("la copy de la première liste:",L)
print(E)