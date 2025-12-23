password = input("Enter password: ")
if len(password) >= 8:
    if any(char.isdigit() for char in password):
        print("Password is valid")
    else:
        print("Password must contain a digit")
else:
    print("Password must be at least 8 characters long")

string = input("Enter a string: ")
if string:
    if string[0].isupper():
        print("String starts with a capital letter")
    else:
        print("String does not start with a capital letter")
else:
    print("String is empty")

num = float(input("Enter a number: "))
if num > 0:
    if num**2 > 100:
        print("Square of the number is greater than 100")
    else:
        print("Square of the number is not greater than 100")
else:
    print("Number is not positive")

value = input("Enter a number: ")
if value.isdigit():
    n = int(value)
    if n % 2 == 0:
        print("Even number")
    else:
        print("Odd number")
else:
    print("Not a digit")

age = int(input("Enter your age: "))
if age >= 18:
    if age >= 60:
        print("Senior citizen")
    else:
        print("Adult")
else:
    print("Minor")

lst = input("Enter a list of numbers separated by space: ").split()
if lst:
    first = int(lst[0])
    if first % 2 == 0:
        print("First element is even")
    else:
        print("First element is odd")
else:
    print("List is empty")

s = input("Enter a string: ")
if len(s) > 5:
    if s.endswith("ing"):
        print("String ends with 'ing'")
    else:
        print("String does not end with 'ing'")
else:
    print("String length is 5 or less")

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
if a == b:
    print("Numbers are equal")
else:
    if a > b:
        print("First number is greater")
    else:
        print("Second number is greater")

grade = input("Enter your grade (A-F): ").upper()
match grade:
    case "A":
        print("Excellent!")
    case "B":
        print("Good job!")
    case "C":
        print("Average performance")
    case "D":
        print("Needs improvement")
    case "F":
        print("Failed")
    case _:
        print("Invalid grade")

day = input("Enter day of the week: ").capitalize()
match day:
    case "Monday":
        print("Start of the week!")
    case "Friday":
        print("End of the work week!")
    case "Saturday" | "Sunday":
        print("It's weekend!")
    case _:
        print("Midweek day")

code = int(input("Enter HTTP status code: "))
match code:
    case 200 | 201 | 202:
        print("Success")
    case 400 | 401 | 403:
        print("Client error")
    case 500 | 501 | 502:
        print("Server error")
    case _:
        print("Unknown status")

subject = input("Enter subject: ").capitalize()
score = float(input(f"Enter score for {subject}: "))
match subject:
    case "Physics" | "Chemistry" if score >= 80:
        print("Excellent in Science!")
    case "English" | "Grammar" if score >= 80:
        print("Excellent in English!")
    case "Maths" if score >= 80:
        print("Excellent in Maths!")
    case _:
        print(f"Needs improvement in {subject}")
