n=list(map(int,input("Enter the element:").split()))
g=int(input("Enter the number to count:"))
c=0
for i in range (len(n)):
    if n[i]==g:
        c=c+1
print(c)

