m=tuple(map(int,input("Enter the elements:").split()))
large=m[0]
for i in m:
    if i>large:
        large=i
print("Largest :",large)
