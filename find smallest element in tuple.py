m=tuple(map(int,input("Enter the elements:").split()))
small=m[0]
for i in m:
    if i<small:
        small=i
print("Largest :",small)
