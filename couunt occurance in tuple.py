n = tuple(map(int, input("Enter the elements: ").split()))
search = int(input("Enter the number to count: "))
o= 0
for i in n:
    if i == search:
        o+= 1

print("Occurrence of:", o)
