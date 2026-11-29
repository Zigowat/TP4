sA = {"P001", "P002", "P003", "P004", "P005"} 
sB = {"P003", "P004", "P006", "P007"} 
print(sA)
print(sB)
h = sA.intersection(sB)
print(h)
x= sA.difference(sB)
print(x)
y=sB.difference(sA)
print(y)
print(x.union(y))
print (len(sA)+ len(sB) - len(sA.intersection(sB)))