#1.
print("სალომე მესხიშვილი")

#2.
name = "სალომე"
surname = "მესხიშვილი"
age = 11
print(name)
print(surname)
print(age)

#3.
num1 = 4
num2 = 1
print(num1-num2)

#4.
name = input("შეიყვანე შენი სახელი: ")
print("გამარჯობა"+name+"!")

#5.
name = input("შეიყვანე შენი სახელი: ")
age = int(input("შეიყვანე შენი ასაკი: "))
print(name+"თქვენ ხართ"+age+"წლის")

#6.
fav_color = input("შეიყვანე საყვარელი ფერი: ")
fav_food = input("შეიყვანე შენი საყვარელი საჭმელი: ")
fav_animal = input("შეიყვანე შენი საყვარელი ცხოველი: ")
print("თქვენი საყვარელი საჭმელია"+fav_food+"თქვენი საყვარელი ფერია"+fav_color+"თქვენი საყვარელი ცხოველია"+fav_animal)

#7.
num1 = float(input("შეიყვანე პირველი რიცხვი: "))
num2 = float(input("შეიყვანე მეორე რიცხვი: "))

print(num1+num2)
print(num1-num2)
print(num1*num2)
print(num1/num2)

#8.
minutes = float(input("შეიყვანე წუთები"))
print(minutes*60)

#9.
x=7
y=2.5
z="hello"
w=True

print(type(x))#int
print(type(y))#float
print(type(z))#str
print(type(w))#bool

#10.
age = int(input("შეიყვანე შენი ასაკი: "))
print(age+10)

#11.
product_price = float(input("შეიყვანე პროდუქტის ფასი: "))
product_quantity = int(input("შეიყვანე პროდუქტის რაოდენობა: "))
full_price = product_price*product_quantity
print(full_price)

#12.
num1 = float(input("შეიყვანე პირველი რიცხვი: "))
num2 = float(input("შეიყვანე მეორე რიცხვი: "))
print(num1>num2)

#13.
num1 = float(input("შეიყვანე პირველი რიცხვი: "))
num2 = float(input("შეიყვანე მეორე რიცხვი: "))
print(num1==num2)

#14.
score = float(input("შეიყვანე შენი ქულა: "))
print(score>=50)