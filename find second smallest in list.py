c=list(map(int,input().split()))
t=c[0]
print(c)
for i in c:
    if i<t:
        t=i
c.remove(t)
print(c)
e=c
d=c[0]
for j in e:
    if j<d:
        d=j
print("Second smallest:",d)
