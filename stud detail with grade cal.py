r=input("Enter the regno:")
n=input("Enter the name:")
d=input("Enter the department:")
c=input("Enter the college name:")
e=input("Enter the email:")
m=int(input("Enter the mobile number:"))

s1=int(input("Enter the mark1:"))
s2=int(input("Enter the mark2:"))
s3=int(input("Enter the mark3:"))
s4=int(input("Enter the mark4:"))
s5=int(input("Enter the mark5:"))

total=(s1+s2+s3+s4+s5)
print("Total:",total)

avg=total/5
print("Average:",avg)

if(avg>=90)and(avg<=100):
    print("Grade A bio maths")
elif(avg>=89)and(avg<=70):
    print("Grade B cs and math")
elif(avg>=69)and(avg<=65):
    print("Grade B cs and math")
elif(avg>=64)and(avg<=60):
    print("Grade c ca and history")
else:
    print("No Grade available")
