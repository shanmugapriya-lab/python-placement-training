c=int(input("Enter the cp:"))
s=int(input("Enter the sp:"))
if(c<s):
    print("profit:",s-c)
elif(c>s):
    print("loss:",c-s)
elif(c==s):
    print("no profit/no loss")
else:
    print("invalid ")
     
