sd=list(map(str,input("Enter the regno,name,dept:").upper().split()))
sub=list(map(str,input("Enter the subjects:").upper().split()))
m=list(map(float,input("Enter the marks:").split()))
t=0
if len(m)==len(sub): 
    for i in m:
        t=t+i
    avg=t/len(m)
    if(avg>=90)and(avg<=100):
        print("Grade A")
    elif(avg>=80)and(avg<=89):
        print("Grade B")
    elif(avg>=70)and(avg<=79):
        print("Grade C")
    elif(avg>=50)and(avg<=69):
        print("Grade D")
    else:
        print("Fail")
    print("student info:",sd)
    print("subjects:",sub)
    print("total:",t)
    print("average:",avg)
else:
    print("invalid input")
