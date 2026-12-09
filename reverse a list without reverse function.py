l=list(map(int,input("Enter the element:").split()))
m=[]
for i in range(len(l)-1,-1,-1):
  a=l[i]
  m.append(a)
print("original",l)
print("Reverse",m)
