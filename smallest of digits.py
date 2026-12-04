n=int(input("Enter the number:"))
a=n
while(n>0):
    d=n%10
    if(d<a):
        a=d
    n=n//10
print("The smallest digit is:",a)
