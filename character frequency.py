n=input("Enter a string:")
c=input("Enter the character:")
t=0
for char in n.lower():
    if char in c:
        t=t+1
print(t)
   

