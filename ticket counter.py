a=int(input("Enter the age:"))
c=input("Enter the class:")
sleeper=200
Ac=500
first=1000 
if(a<=5):
    print("Ticket free")
elif(a>5)and(a<12):
    if(c=='sleeper'):
        fare=200*0.5
        total=200-fare
        print("Fare:",total)
    elif(c=='Ac'):
        fare=500*0.5
        total=500-fare
        print("Fare:",total)
    else:
        fare=1000*0.5
        total=1000-fare
        print("Fare:",total)
elif(a>=13)and(a<=59):
    if(c=='sleeper'):
        print("Fare:",sleeper)
    elif(c=='Ac'):
        print("Fare:",Ac)
    else:
        print("Fare:",first)
elif(a>=60):
    if(c=='sleeper'):
        fare=200*0.3         bn
        total=200-fare
        print("Fare:",total)
    elif(c=='Ac'):
        fare=500*0.3
        total=500-fare
        print("Fare:",total)
    else:
        fare=1000*0.3
        total=1000-fare
        print("Fare:",total)
else:
    print("invalid")
    
        
