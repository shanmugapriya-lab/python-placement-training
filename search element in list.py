n=list(map(int,input("Enter the element:").split()))
s=int(input("Enter the element:"))
print(n)
for i in range(len(n)):
    if n[i]==s:
        print("Exist")
        break
    
else:
    print("not")
    
    
