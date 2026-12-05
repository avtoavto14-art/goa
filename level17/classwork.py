#1.
password=input("შეიყვანე პაროლი: ")
if password=="123":
   print("გაიხსნა")
else:
   print("შეცდომა")   

#2.
num=int(input("შეიყვანე რიცხვი: "))
if num==10:
   print("მოიგე")
else:
   print("სცადე თავიდან")

#3.
score=int(input("შეიყვანე ქულა"))
if score>="50":
   print("ჩააბარე")
else:
   print("ჩაიჭერი")

#4.
traffic_light_color=input("შეიყვანე შუქნიშნის ფერი: ")
if traffic_light_color=="წითელი":
    print("გაჩერდი")
elif traffic_light_color=="მწვანე":
   print("წადი")
else:
   print("მოიცადე")

#5.
Temperature=int(input("შეიყვანე ტემპერატურა: "))
if Temperature==25:
   print("ცხელა")
elif Temperature==10:
   print("თბილა")
else:
   print("ცივა")

#6.
score=int(input("შეიყვანე ქულა: "))
if score>=90:
   print("საუკეთესო")
elif score>=70:
   print("კარგია")
elif score>=50:
   print("საშუალო")
else:
   print("ჩაიჭერი")

#7.
dragon_weight=int(input("შეიყვანე დრაკონის წონა: "))
if dragon_weight>1000:
   print("გიგანტურია")
elif dragon_weight>=500:
   print("დიდია")
elif dragon_weight>=100:
   print("პატარაა")
else:
   print("ბარტყია")

#8.
pizza_size=input("შეიყვანე პიცის ზომა: ")
if pizza_size=="S":
   print("10 ლარი")
elif pizza_size=="M":
   print("15 ლარი")
elif pizza_size=="L":
   print("20 ლარი")
elif pizza_size=="XL":
   print("25 ლარი")
else:
   print("არასწორი ზომაა")

#9.
level=int(input("შეიყვანე თამაშის დონე: "))
if level=="1":
   print("მარტივია")
elif level=="2":
   print("საშუალო")
elif level=="3":
   print("რთულია")
else:
   print("ძალიან რთულია")

#10.
quiz_level=(input("შეიყვანე ქვიზის დონე: "))
if quiz_level=="A":
   print("მარტივი")
elif quiz_level=="B":
   print("რთული")
else:
   print("ძალიან რთული")