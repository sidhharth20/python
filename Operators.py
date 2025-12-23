num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
print("Sum:", num1 + num2)

print("29 % 5 =", 29 % 5)

num = 6
print("Square of", num, "=", num ** 2)

print("17 // 4 =", 17 // 4)

a, b = 7, 8
print("Multiplication:", a * b)

x, y = 10, 10
print("x == y:", x == y)

print("45 > 20:", 45 > 20)

print('"apple" < "banana":', "apple" < "banana")

num = 99
print("num <= 100:", num <= 100)

print("10 != 15:", 10 != 15)

num = 25
print("10 < num < 50:", 10 < num < 50)

num = 150
print("num < 0 or num > 100:", num < 0 or num > 100)

flag = True
print("not flag:", not flag)

print("(5>3) and (10<20):", (5 > 3) and (10 < 20))

print("(7==7) or (8<5):", (7 == 7) or (8 < 5))

var = 25
print("var =", var)

var += 10
print("var after +=10:", var)

var -= 5
print("var after -=5:", var)

var *= 3
print("var after *=3:", var)

var /= 2
print("var after /=2:", var)

print("6 & 3 =", 6 & 3)
print("6 | 3 =", 6 | 3)
print("6 ^ 3 =", 6 ^ 3)
print("5 << 2 =", 5 << 2)
print("16 >> 3 =", 16 >> 3)

list1 = [1,2,3]
list2 = [1,2,3]
print("list1 is list2:", list1 is list2)

list3 = list1
print("list1 is list3:", list1 is list3)

tuple1 = (1,2)
tuple2 = (1,2)
print("tuple1 is not tuple2:", tuple1 is not tuple2)

str1 = "hello"
str2 = str1
print("str1 is str2:", str1 is str2)

list_copy = list1[:]
print("list_copy is not list1:", list_copy is not list1)

print("5 in [1,2,3,4,5]:", 5 in [1,2,3,4,5])
print('"a" in "apple":', "a" in "apple")
print('"dog" not in ["cat","cow","goat"]:', "dog" not in ["cat","cow","goat"])
print("10 in (15,18,10,89):", 10 in (15,18,10,89))
print('"Python" not in ["Java","C++","Ruby"]:', "Python" not in ["Java","C++","Ruby"])

x = 20
y = 10
print("(x - y == 10) and (x / y == 2):", (x - y == 10) and (x / y == 2))

a, b = 18, 9
print("(a // b == 2) and (a % b == 0):", (a // b == 2) and (a % b == 0))

m, n = 7, 3
print("(m * n == 21) or (m + n == 12):", (m * n == 21) or (m + n == 12))

p, q = 16, 4
print("(p / q == 4) and (p ** q == 256):", (p / q == 4) and (p ** q == 256))

x, y = 25, 5
print("(x % y == 0) and not (x < y):", (x % y == 0) and not (x < y))

a, b = 11, 2
print("(a // b == 5) and (a % b == 1):", (a // b == 5) and (a % b == 1))

p, q = 7, 14
print("(p * 2 == q) and (q % p == 0):", (p * 2 == q) and (q % p == 0))

a, b = 12, 6
print("(a / b == 2) and (a % b == 0):", (a / b == 2) and (a % b == 0))

x, y = 9, 3
print("(x > y) and (x % y == 0):", (x > y) and (x % y == 0))

m, n = 5, 25
print("(n / m == 5) or (m * m == n):", (n / m == 5) or (m * m == n))

p, q = 8, 2
print("(p ** q == 64) and (p / q == 4):", (p ** q == 64) and (p / q == 4))

a, b = 15, 4
print("(a // b == 3) and not (a % b == 0):", (a // b == 3) and not (a % b == 0))

s = "developer"
print("'d' in s:", 'd' in s)

s = "programming"
print("'x' not in s:", 'x' not in s)

lst = [2,4,6,8,10]
print("6 in lst:", 6 in lst)

lst = [100,200,300]
print("150 not in lst:", 150 not in lst)

d = {"x":10, "y":20}
print("'z' not in d:", 'z' not in d)

s = "datastructure"
print('"struct" in s:', "struct" in s)

s = "computerscience"
print('("science" in s and "math" not in s):', ("science" in s and "math" not in s))

s = "informationtechnology"
print('("tech" in s and "IT" not in s):', ("tech" in s and "IT" not in s))

s = "machinevision"
vision_input = input("Enter a substring to check in 'machinevision': ")
print("Is input in s?:", vision_input in s)

s = "natural language processing"
print('("language" in s and "speech" not in s):', ("language" in s and "speech" not in s))

t = (10, 20, 30)
a, b, c = t
print(a, b, c)

t = ("apple","banana","cherry","mango")
x, *rest, y = t
print(x, rest, y)

t = (5,10,15,20,25)
a, b, *rest = t
print(a, b, rest)

t = (100,200,300,400)
w, x, y, z = t
print("Sum:", w + x + y + z)

t = ("Python","Java","C","C++","Go")
lang1, *others, lang2 = t
print(lang1, lang2, others)