n =int(input("n = "))
for i in range(1, n+1):
    for j in range(1,i+2):
      s=0
      s2=0
      for l in str(j):
        s+=1
      for m in str(j):
        s2+= int(m)**s
    if s2==int(j):
          print(f"{j} est un Nombres d'Armstrong ")
        
