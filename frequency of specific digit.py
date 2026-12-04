i=int(input("Enter the number:"))
n=int(input("Enter the digit:"))
c=0
while(i>0):
    d=i%10
    if(d==n):
        c=c+1
    i=i//10
print("frequency:",c)
    
    
    
