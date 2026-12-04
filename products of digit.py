n=int(input("Enter the number:"))
t=1
while(n>0):
    d=n%10
    t=t*d
    n=n//10
print("number:",t)
    
