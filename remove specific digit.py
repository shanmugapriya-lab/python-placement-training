n=int(input("Enter the number:"))
m=int(input("Enter the digit:"))
result=0
p=1
while(n>0):
    r=n%10
    if r!=m:
        result+=r*p
        p*=10
    n=n//10
print(result)
