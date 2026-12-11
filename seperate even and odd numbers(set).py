s=set(range(1,31))
e=set()
o=set()
for i in s:
    if i%2==0:
        e=e|{i}
    else:
        o=o|{i}
print("even:",e)
print("odd:",o)
