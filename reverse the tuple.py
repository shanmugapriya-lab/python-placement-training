n = tuple(map(int,input("Enter the elements: ").split()))
rev=()
for i in n:
    rev=(i,)+rev
print("Reversed tuple:", rev)
