n=[1,2,3,4,5]
s=int(input("Enter the search element:"))
t=0
for i in n:
    if i==s:
        t=t+1   
if t==1:
    print("exist")
else:
    print("not exist")
    
