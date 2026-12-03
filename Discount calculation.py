a=int(input("Enter the amount:"))
if(a<=0):
    print("invalid")
elif(a<5000):
    print("no discount")
elif(a>=5000)and(a<10000):    
    d=a*0.1
    print("Discount amount:",a-d)
elif(a>=10000):
    d2=a*0.2
    print("Discount amount:",a-d2)
   
else:
    print("Invalid amount")
