#1.
number=int(input("შეიყვანე რიცხვი"))
if number=="positive":
    print("positive")
elif number=="negative":
    print("negative")
elif number=="zero":
    print("zero")

#2.
exam_score=int(input("შეიყვანე გამოცდის ქულა: "))
if exam_score==100:
    print("Excellent")
elif exam_score==70:
    print("Good")
elif exam_score==50:
    print("Average")
elif exam_score==0:
    print("Failed")

#3.
number=int(input("შეიყვანე რიცხვი: "))
if number==1:
    print("Monday")
elif number==2:
    print("Tuesday")
elif number==3:
    print("Wednesday")
elif number==4:
    print("Thursday")
elif number==5:
    print("Friday")
elif number==6:
    print("Saturday")
elif number==7:
    print("Sunday")

#4.
temperature=int(input("შეიყვანე ტემპერატურა: "))
if temperature>30:
    print("Very hot")
elif temperature==20:
    print("Warm")
elif temperature==10:
    print("Cool")
elif temperature==0:
    print("Cold")
elif temperature>0:
    print("Freezing")