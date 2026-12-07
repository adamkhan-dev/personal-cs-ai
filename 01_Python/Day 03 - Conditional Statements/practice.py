#exercise 01
age=21
if age>=18:
    print("You are an adult ")

#exercise 02
temperature=35
if temperature>30:
    print("It's a hot day")

#exercise 03
marks=42
if marks>=50:
    print("You passed")
else:
    print("You failed")

#exercise 04
number=7
if number % 2==0:
    print("Even Number")
else:
    print("Odd Number")

#grade calculator
marks=85
if marks>=80:
    print("Grade A")
elif marks>=70:
    print("Grade B")
elif marks>=60:
    print("Grade C")
else:
    print("Fail")

#Traffic Light
light="yellow"
if light=="green":
    print("Go")
elif light=="yellow":
    print("Slow Down")
elif light=="red":
    print("Stop")
else:
    print("Invalid traffic light")


#Logical Operators (AND , OR , NOT)
age = 21
has_license = True

if age >= 18 and has_license == True:
    print("You can drive.")

#----------------------------------------
day = "Saturday"

if day == "Saturday" or day == "Sunday":
    print("It's the weekend.")
#-----------------------------------
is_logged_in = False

if not is_logged_in:
    print("User is already logged in")
else:
    print("Plx log in")

#------------------------
has_id_card = True
has_ticket = False

if has_id_card:
    if has_ticket:
        print("Entry allowed")
    else:
        print("Ticket Required")
else:
    print("ID Card required")


#combining conditions
fruits = ["apple", "banana", "mango"]

if "mango" in fruits:
    print("Mango is available.")
#-----------------------------------
age = 16
is_student = True
is_weekend = False

if age<18 or is_student:
    print("Discount available.") 
else:
    print("Regular ticket price")
if is_weekend:
         print("Weekend surcharge may apply.")



