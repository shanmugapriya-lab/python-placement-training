#ATM
a=int(input("Enter the pin:"))
b=int(input("Enter the amount:"))
d=1234
c=5000
if(a==d):
    print("correct pin")
else:
    print("wrong pin")
if(b>=0)and(b<c):
    print("Transaction possible")
    print("Available bal:",c-b)
else:
    print("Insufficient balance")
