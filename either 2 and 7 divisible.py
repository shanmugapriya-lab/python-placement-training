a=int(input("Enter the number:"))
if(a%2==0)or(a%7==0):
    print("The number is valid")
elif(a%2!=0):
    print("The number is not divisible by 2")
elif(a%7!=0):
    print("The number is not divisible by 7")
else:
    print("The number is not divisible by 2 and 7")
    

