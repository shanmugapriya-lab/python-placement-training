n=int(input("Enter the number:"))
count=0
if n>1:
    for i in range(1,n+1):
        if n%i==0:
            count=count+1
    if count==2:
        print("Its prime")
    else:
        print("Not a prime")
else:
    print("Not a prime")
