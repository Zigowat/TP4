n =int(input("n = "))
s=0
s2=0
for i in str(n):
    s+=1
for i in str(n):
    j=int(i)
    m=j**s
    s2=s2+m
if s2==n:
    print(f"{n} est un Nombres d'Armstrong ")
else:
   print(f"{n} n'est pas un Nombres d'Armstrong ")