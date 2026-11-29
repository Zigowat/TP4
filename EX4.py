A = [36.8, 37.2, 37.0, 36.9] 
B = [37.1, 38.0, 37.5, 37.3]
c =A+B
print("la moyene est :", sum(c)/len(c))
print("la valeur maximale est:", max(c))
print("la valeur minimale est:", min(c))
print("les valeurs supérieures à 37.5 :")
for i in c :
    if i> 37.5:
        print("*",i)
x=c.sort()
print(x)
j=0
for i in range(0,len(c)):
    if j>c[i]:
        j=c[i]
    else:
        n=j
        j=c[i]
print(c)