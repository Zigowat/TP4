F = [72, 75, 80, 78, 85, 90, 76, 82]
F.append(77)
F.sort()
F.sort(reverse= True )
print("le nombre de mesures égales à 80:", F.count(80))
x=F.count(90)
if x != 0:
    print(" la fréquence 90 existe dans la liste ")
else:
    print(" la fréquence 90 il n'existe pas dans la liste")
F1=[] 
for i in F :
    if i>80:
        F1.append(i)
print(F1)
print(" la moyenne des fréquences:", sum(F)/len(F))