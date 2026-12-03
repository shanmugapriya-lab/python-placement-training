a=int(input("Enter a number:"))
b=int(input("Enter a number:"))
c=int(input("Enter a number:"))
if(a>b)and(a>c):
    if(b>c):
        print("second largest:",b)
    else:
        print("second largest:",c)
elif(b>a)and(b>c):
    if(a>c):
        print("second largest:",a)
    else:
        print("second largest:",c)
else:
    print("second largest:",c)
            
