T = [36.8, 37.1, 37.5, 38.2, 37.9, 37.4]
l=[]
print("la première température:",T[0] )
print('la dernière température:',T[-1])
print('la température à la troisième heure:',T[2])
T.append(37.2)
T.insert(1, 37.0)
T.remove(38.2)
print('le nombre de températures enregistrées:' ,len(T))
print('la température moyenne est:', sum(T)/len(T))
print("la température maximale ", max(T))
print("la température  minimale" , min(T))
for i in T :
    if i > 37.5 :
        l.append(i)

print("les températures supérieures à 37.5 °C:", l)
print(T)