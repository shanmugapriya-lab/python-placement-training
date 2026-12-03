n=int(input("Enter the number:"))
d=0
t=0
while n>0:
    d=n%10
    t=t+d
    n=n//10
    print("Total:",t)
