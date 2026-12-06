#Data Types
name="adam"
age=21
height=173.2
is_student=True
favourite_language="python,java"

print(type(name))
print(type(age))
print(type(height))
print(type(is_student))
print(type(favourite_language))

#Type Conversion
age=int(input("Enter your age: "))
print("Your currrent age is " + str(age))
print("After 5 years your age will be " + str(age+5))

#Mathematical Operations
a=20
b=6
print(f"sum {a+b}\nsubtract {a-b}\nmultiply {a*b}\ndivide {a/b}\nmodulus {a%b}\nexponentiation {a**b}\nfloor division {a//b}")

#Number Manipulation
number=3.75689
print(round(number,2))
print(abs(-25))
print(pow(3,5))

# f-strings practice
price = 250
quantity = 4
print(f"I bought {quantity} items for a total of {price*quantity} rupees.")

