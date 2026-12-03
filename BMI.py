w=float(input("Enter the weight in kg:"))
h=float(input("Enter the heightin m:"))
BMI=w/(h**2)
if(BMI<18.5):
    print("underweight,BMI:",BMI)
elif(BMI>=18.4)and(BMI<24.9):
    print("normal,BMI:",BMI)
elif(25>=BMI)and(BMI<=29.9):
    print("overweight,BMI:",BMI)
else:
    print("obese,BMI:",BMI)
