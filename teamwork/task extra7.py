#Ask the user to enter their weight in kilograms and height in meters using input().Calculate the Body Mass Index (BMI) using the given formula.

#task extra7
weight=float(input("enter your weight(kg):"))
height=float(input("enter your height(m)"))
BMI=weight/height**2
if BMI<18.5:
    print("underweight")
elif BMI>=18.5 and BMI<25:
    print("normal wight")
elif BMI>=25 and BMI<30:
    print("overweight")
else:
    print("obese")