print("----Welcome to Python pizza----")
pizza_size=input("What pizza size do you want (S,M,L) ?\n")
pepperoni=input("Do you want pepperoni (Y/N) ?\n")
extra_cheese=input("Do you want extra cheese (Y/N) ?\n")

small=500
medium=800
large=1200

if pepperoni=="Y":
    if pizza_size=="S":
        total_bill=small+100
    elif pizza_size=="M":
        total_bill=medium+150
    elif pizza_size=="L":
        total_bill=large+150
elif pepperoni=="N":
    if pizza_size=="S":
        total_bill=small
    elif pizza_size=="M":
        total_bill=medium
    elif pizza_size=="L":
        total_bill=large

if extra_cheese=="Y":
    total_bill=total_bill+100
else:
    total_bill

print(f"Your final bill is Rs. {total_bill}")