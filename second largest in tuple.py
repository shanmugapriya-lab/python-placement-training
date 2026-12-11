c=tuple(map(int,input().split()))
t=c[0]
print(c)
for i in c:
    if i>t:
        t=i
e=c
d=c[0]
for j in e:
    if j!=t:
        if t!=e or j>d:
            d=j
print("Second Largest:",d)
