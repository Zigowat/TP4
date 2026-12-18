ch = input('donez moi le mot: ')
v=""
m=""
d=""
for i in ch :
    if i!="n":
        v+=i
    
    else:
        break
v=v+"n"
for j in v:
    m=j+m
for k in m:
    if k != "t":
        d=d+k
    else :
        break
d= d +"t"
if d == "noht":
    print (" le motif est trouvé ")
else:
    print (" le motif n'est pas trouvé ")
