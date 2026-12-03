m=int(input("Enter the maths mark:"))
s=int(input("Enter thhe science mark:"))
if(m>=35)and(s>=35):
    print("pass")
elif(m<35):
    print("fail in maths")
elif(s<35):
    print("fail in science")
else:
    print("fail in both subjects")
