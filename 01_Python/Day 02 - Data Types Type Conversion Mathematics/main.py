print("----Welcome to the Tip Calculator----")
bill_amount=float(input("What was the total bill $?\n"))
tip_percentage=int(input("What percentage tip would you like to give(10,15,20 %) ?\n"))
total_people=int(input("How many people will split the bill ?\n"))

tip_amount=bill_amount * (tip_percentage/100)

total_bill=tip_amount+bill_amount
bill_per_person=round(total_bill/total_people,2)

print(f"Each person would pay ${bill_per_person:.2f}")
