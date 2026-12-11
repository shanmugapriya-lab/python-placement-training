s1=set(map(int,input("Enter the numbers:").split()))
s2=set(map(int,input("Enter the numbers:").split()))
c=set()
for i in s1:
    if i in s2:
        c.add(i)
        print(c)
    
