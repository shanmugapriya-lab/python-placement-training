n=tuple(map(int,input("Enter the elements:").split()))
d=()
for i in n:
    if i not in d:
        d+= (i,)
print("Tuple:",d)
