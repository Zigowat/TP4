ch = input("donner moi le mots: ")
p=""
s=0
k=""
for i in ch:
    v=""
    v+=i
    if p==v:
      s=s+1
    else :
      if p!="":
       k=k+p+ str(s)
      p=v
      s=1
k=k+p+ str(s)
print(k)

