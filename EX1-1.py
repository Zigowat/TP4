n = int(input("n= "))
s = 0
for i in range(1,(n//2)+1):
    if n%i==0:
        s=s+i
if s==n:
    print(f"le nombr {n} est un nombre parfait")
else:
    print(f"le nombr {n} n'est pas un nombre parfait")
