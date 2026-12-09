n = tuple(map(int, input("Enter the elements: ").split()))
e=()
for i in n:
    if i%2== 0:
        e=e+(i,)
print("Even tuple:",e)
