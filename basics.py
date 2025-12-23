name = input("Enter your name: ")
print(f"Hello, {name}! Welcome to Python.")

age  = int(input("Enter your Age: "))
print(f"Yoy are {age} years old. Next year you will be {age + 1}.")

length = int(input("Enter the Length of Rectangle: "))
width = int(input("Enter the width of Rectangle: "))
print(f"Area of a Rectangle is {length * width}")

radius = int(input("Enter the Radius: "))
print(f"Circumference of the circle is {2 * 3.142 * radius}.sid")

fname = input("Enter the first name: ")
lname = input("Enter the Last name: ")
print("Your full name is ",fname,lname)

principle = int(input("Enter the Principle Amount: "))
rate = int(input("Enter the Rate of Interest: "))
time = int(input("Enter the years: "))
simple_interest = (principle * rate * time) / 100
print(f"Simple Interest for {principle},{rate} and {time} is {simple_interest}.")

tempreture = int(input("Enter the Tempreture in Celsius: "))
f = (tempreture * 9/5) + 32
print(f"{tempreture}C is equal to {f}F.")

maths = int(input("Enter the Marks of Mathematics: "))
Eng = int(input("Enter the Marks of English: "))
phy = int(input("Enter the Marks of Physics: "))
chem = int(input("Enter the Marks of Chemistry: "))
bio = int(input("Enter the Marks of Biology: "))
percentage = ((maths + Eng + phy + chem + bio)/500) * 100
print(f"You Scored {percentage} in Total.")

product_name = input("Enter the Name of Product: ")
price = int(input("Enter the price of Product: "))
quantity = int(input("Number of Items: "))
total = price * quantity
print(f"Total cost for {quantity} {product_name}'s at Rs. {total} ")

number = int(input("Enter the Number: "))
print(f"The {number} is {number ** 2} and the Cube is {number ** 3}.")

snum = input("Enter the Number: ")
inum = int(snum)
print(f"The Square of Number is {inum ** 2}")

numb = int(input("Enter the Number: "))
snumb = float(numb)
print(f"Integer value is {numb} and String value is {snumb}")

n1 = float(input("Enter the Number in decimal: "))
n2 = int(n1)
print(f"{n1} is an float and {n2} is Integer.")

n3 = int(input("Enter the Number: "))
n4 = str(n3)
print(f"The number is {n4}")

nn = input("Enter the first Number: ")
mm = input("Enter the second Number: ")
n = int(nn)
m = int(mm)
print(f"The Sum of Numbers is {n + m}")

name = input("Enter your name: ")
print(f"My name is {name}")

age  = int(input("Enter your age: "))
print(f"I am {age} years old.")

a = int(input("Enter Number one: "))
b = int(input("Enter Number two: "))
s = a + b
print(f"The Sum is {s}.")


pi = 3.14159
print(f"The value of PI is {pi}.")

country = "India"
print(f"I live in {country}.")

s1 = "sidhharth"
s2 = "Laksh"
print(f"{s1} {s2}")

m1 = 55
m2 = 67
m3 = 54
total = m1 + m2 + m3
print("Total is ",total)

val = True
c = type(val)
print("The is ",c)

numbe = 56.78
print(f"The Number is {numbe}.")

x = 10
y = 20
print(f"Before swapping: x = {x}, y = {y}")
temp = x
x = y
y = temp
print(f"After swapping: x = {x}, y = {y}")