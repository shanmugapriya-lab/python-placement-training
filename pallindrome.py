n=int(input("Enter the number :"))
r=0
p=n
while(n>0):
    d=n%10
    r=r*10+d
    n=n//10
if(p==r):
    print("pallindrome")
else:
    print("not a pallindrome")
    
